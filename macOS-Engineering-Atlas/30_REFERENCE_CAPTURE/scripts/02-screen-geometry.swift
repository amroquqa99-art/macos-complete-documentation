// Read-only screen geometry probe for the macOS Engineering Atlas.
// Prints JSON to stdout. Compile with:
//   swiftc 02-screen-geometry.swift -o 02-screen-geometry
// The deployment target must be macOS 12.0 or later: safeAreaInsets and
// maximumFramesPerSecond are macOS 12.0+ APIs and are read unconditionally.
import AppKit
import CoreGraphics
import Foundation

struct ScreenRecord: Encodable {
    let build: String
    let model: String
    let hostName: String
    let isVMHost: Bool
    let timestamp: String
    let screens: [Screen]

    struct Screen: Encodable {
        let displayID: CGDirectDisplayID
        let localizedName: String
        let frame: Rect
        let visibleFrame: Rect
        let backingScaleFactor: Double
        let maximumFramesPerSecond: Int
        let safeAreaInsets: Insets
        let auxiliaryTopLeftArea: Rect?
        let auxiliaryTopRightArea: Rect?

        struct Rect: Encodable { let x: Double; let y: Double; let width: Double; let height: Double }
        struct Insets: Encodable { let top: Double; let left: Double; let bottom: Double; let right: Double }
    }
}

let iso = ISO8601DateFormatter()
iso.formatOptions = [.withInternetDateTime]

// Documented hypervisor indicator: 1 inside a VM, 0 on bare metal.
// kern.hv_vmm_present is documented by Apple and read-only.
var hvPresent: Int32 = 0
var hvSize = Int32(MemoryLayout<Int32>.size)
sysctlbyname("kern.hv_vmm_present", &hvPresent, &hvSize, nil, 0)
let isVM = (hvPresent == 1)

var screens: [ScreenRecord.Screen] = []
for screen in NSScreen.screens {
    let displayKey = NSDeviceDescriptionKey("NSScreenNumber")
    let displayID = (screen.deviceDescription[displayKey] as? NSNumber)?.uint32Value ?? 0

    func rect(_ r: NSRect) -> ScreenRecord.Screen.Rect {
        .init(x: Double(r.origin.x), y: Double(r.origin.y), width: Double(r.size.width), height: Double(r.size.height))
    }
    var auxLeft: ScreenRecord.Screen.Rect?
    var auxRight: ScreenRecord.Screen.Rect?
    // safeAreaInsets and maximumFramesPerSecond are macOS 12.0+.
    if #available(macOS 12.0, *) {
        if let area = screen.auxiliaryTopLeftArea { auxLeft = rect(area) }
        if let area = screen.auxiliaryTopRightArea { auxRight = rect(area) }
    }
    let insets = screen.safeAreaInsets

    screens.append(.init(
        displayID: displayID,
        localizedName: screen.localizedName,
        frame: rect(screen.frame),
        visibleFrame: rect(screen.visibleFrame),
        backingScaleFactor: Double(screen.backingScaleFactor),
        maximumFramesPerSecond: screen.maximumFramesPerSecond,
        safeAreaInsets: .init(top: Double(insets.top), left: Double(insets.left),
                              bottom: Double(insets.bottom), right: Double(insets.right)),
        auxiliaryTopLeftArea: auxLeft,
        auxiliaryTopRightArea: auxRight))
}

let version = ProcessInfo.processInfo.operatingSystemVersion
let record = ScreenRecord(
    build: "\(version.majorVersion).\(version.minorVersion).\(version.patchVersion)",
    model: {
        var size = 0
        sysctlbyname("hw.model", nil, &size, nil, 0)
        var buffer = [CChar](repeating: 0, count: size)
        sysctlbyname("hw.model", &buffer, &size, nil, 0)
        return String(cString: buffer)
    }(),
    hostName: ProcessInfo.processInfo.hostName,
    isVMHost: isVM,
    timestamp: iso.string(from: Date()),
    screens: screens)

let encoder = JSONEncoder()
encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
FileHandle.standardOutput.write(try! encoder.encode(record))