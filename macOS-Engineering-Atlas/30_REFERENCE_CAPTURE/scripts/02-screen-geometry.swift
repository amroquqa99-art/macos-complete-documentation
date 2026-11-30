// Read-only screen geometry probe for the macOS Engineering Atlas.
// Prints JSON to stdout. Compile with: swiftc 02-screen-geometry.swift -o 02-screen-geometry
import AppKit
import CoreGraphics

struct ScreenRecord: Encodable {
    let build: String
    let model: String
    let isVMHost: Bool
    let timestamp: String
    let screens: [Screen]

    struct Screen: Encodable {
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

var screens: [ScreenRecord.Screen] = []
for screen in NSScreen.screens {
    let f = screen.frame
    let v = screen.visibleFrame
    let insets = screen.safeAreaInsets
    func rect(_ r: NSRect) -> ScreenRecord.Screen.Rect {
        .init(x: Double(r.origin.x), y: Double(r.origin.y), width: Double(r.size.width), height: Double(r.size.height))
    }
    var auxLeft: ScreenRecord.Screen.Rect?
    var auxRight: ScreenRecord.Screen.Rect?
    if #available(macOS 12.0, *) {
        if let area = screen.auxiliaryTopLeftArea { auxLeft = rect(area) }
        if let area = screen.auxiliaryTopRightArea { auxRight = rect(area) }
    }
    screens.append(.init(
        localizedName: screen.localizedName,
        frame: rect(f),
        visibleFrame: rect(v),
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
    model: Host.current().localizedName ?? "unknown",
    isVMHost: ProcessInfo.processInfo.hostName.isEmpty ? false : false,
    timestamp: iso.string(from: Date()),
    screens: screens)

let encoder = JSONEncoder()
encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
FileHandle.standardOutput.write(try! encoder.encode(record))