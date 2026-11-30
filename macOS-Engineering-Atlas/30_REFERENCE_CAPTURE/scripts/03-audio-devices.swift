// Read-only audio device probe for the macOS Engineering Atlas.
// Lists devices, default device, sample rates and stream configuration size.
// No state is changed. Compile with: swiftc 03-audio-devices.swift -o 03-audio-devices
import CoreAudio
import Foundation

func fourCC(_ value: UInt32) -> String {
    let bytes: [UInt8] = [
        UInt8(truncatingIfNeeded: value >> 24), UInt8(truncatingIfNeeded: value >> 16),
        UInt8(truncatingIfNeeded: value >> 8), UInt8(truncatingIfNeeded: value)
    ]
    return String(bytes: bytes, encoding: .ascii)?.trimmingCharacters(in: .controlCharacters) ?? "?"
}

struct Device: Encodable {
    let id: AudioDeviceID
    let name: String
    let uid: String
    let manufacturer: String
    let inputStreamCount: Int
    let outputStreamCount: Int
    let transportType: String
    let nominalSampleRate: Double
    let isDefaultInput: Bool
    let isDefaultOutput: Bool
    let isDefaultSystemOutput: Bool
}

struct Payload: Encodable {
    let timestamp: String
    let devices: [Device]
}

func stringProperty(_ device: AudioDeviceID, _ selector: AudioObjectPropertySelector) -> String {
    var address = AudioObjectPropertyAddress(mSelector: selector, mScope: kAudioObjectPropertyScopeGlobal, mElement: kAudioObjectPropertyElementMain)
    var value: CFString? = nil
    var size = UInt32(MemoryLayout<CFString?>.size)
    guard AudioObjectGetPropertyData(device, &address, 0, nil, &size, &value) == noErr else { return "" }
    return (value as String?) ?? ""
}

func uInt32Property(_ device: AudioDeviceID, _ selector: AudioObjectPropertySelector) -> UInt32? {
    var address = AudioObjectPropertyAddress(mSelector: selector, mScope: kAudioObjectPropertyScopeGlobal, mElement: kAudioObjectPropertyElementMain)
    var value = UInt32(0)
    var size = UInt32(MemoryLayout<UInt32>.size)
    guard AudioObjectGetPropertyData(device, &address, 0, nil, &size, &value) == noErr else { return nil }
    return value
}

func streamCount(_ device: AudioDeviceID, scope: AudioObjectPropertyScope) -> Int {
    var address = AudioObjectPropertyAddress(mSelector: kAudioDevicePropertyStreams, mScope: scope, mElement: kAudioObjectPropertyElementMain)
    var size = UInt32(0)
    guard AudioObjectGetPropertyDataSize(device, &address, 0, nil, &size) == noErr else { return 0 }
    return Int(size) / MemoryLayout<AudioStreamID>.size
}

func systemDefault(_ selector: AudioObjectPropertySelector) -> AudioDeviceID? {
    var address = AudioObjectPropertyAddress(mSelector: selector, mScope: kAudioObjectPropertyScopeGlobal, mElement: kAudioObjectPropertyElementMain)
    var id = AudioDeviceID(0)
    var size = UInt32(MemoryLayout<AudioDeviceID>.size)
    // Device IDs start at 1, so a failed read returning 0 must not be compared
    // as if it were a device. Report the failure instead of guessing.
    guard AudioObjectGetPropertyData(AudioObjectID(kAudioObjectSystemObject), &address, 0, nil, &size, &id) == noErr, id != 0 else { return nil }
    return id
}

func sampleRate(_ device: AudioDeviceID) -> Double {
    var address = AudioObjectPropertyAddress(mSelector: kAudioDevicePropertyNominalSampleRate, mScope: kAudioObjectPropertyScopeGlobal, mElement: kAudioObjectPropertyElementMain)
    var value = Float64(0)
    var size = UInt32(MemoryLayout<Float64>.size)
    guard AudioObjectGetPropertyData(device, &address, 0, nil, &size, &value) == noErr else { return 0 }
    return value
}

let defaultIn = systemDefault(kAudioHardwarePropertyDefaultInputDevice)
let defaultOut = systemDefault(kAudioHardwarePropertyDefaultOutputDevice)
let defaultSystem = systemDefault(kAudioHardwarePropertyDefaultSystemOutputDevice)

var propertySize = UInt32(0)
var deviceAddress = AudioObjectPropertyAddress(mSelector: kAudioHardwarePropertyDevices, mScope: kAudioObjectPropertyScopeGlobal, mElement: kAudioObjectPropertyElementMain)
AudioObjectGetPropertyDataSize(AudioObjectID(kAudioObjectSystemObject), &deviceAddress, 0, nil, &propertySize)
let count = Int(propertySize) / MemoryLayout<AudioDeviceID>.size
var ids = [AudioDeviceID](repeating: 0, count: count)
AudioObjectGetPropertyData(AudioObjectID(kAudioObjectSystemObject), &deviceAddress, 0, nil, &propertySize, &ids)

let iso = ISO8601DateFormatter()
iso.formatOptions = [.withInternetDateTime]

let devices: [Device] = ids.map { id in
    Device(
        id: id,
        name: stringProperty(id, kAudioObjectPropertyName),
        uid: stringProperty(id, kAudioDevicePropertyDeviceUID),
        manufacturer: stringProperty(id, kAudioObjectPropertyManufacturer),
        inputStreamCount: streamCount(id, scope: kAudioObjectPropertyScopeInput),
        outputStreamCount: streamCount(id, scope: kAudioObjectPropertyScopeOutput),
        transportType: uInt32Property(id, kAudioDevicePropertyTransportType).map(fourCC) ?? "",
        nominalSampleRate: sampleRate(id),
        isDefaultInput: id == defaultIn,
        isDefaultOutput: id == defaultOut,
        isDefaultSystemOutput: id == defaultSystem)
}

// JSONEncoder, not JSONSerialization: the payload is [String: [Encodable struct]],
// which JSONSerialization cannot serialise and would abort on at runtime.
let payload = Payload(timestamp: iso.string(from: Date()), devices: devices)
let encoder = JSONEncoder()
encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
FileHandle.standardOutput.write(try! encoder.encode(payload))