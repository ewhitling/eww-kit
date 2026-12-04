// Strata tokens for SwiftUI. Generated from tokens/tokens.json by tools/themes/build.py. Do not edit.
import SwiftUI

public enum StrataTheme { case night, paper }

public struct Strata {
    public let theme: StrataTheme
    public var ground: Color { theme == .night ? Color(red: 0.098, green: 0.098, blue: 0.110) : Color(red: 0.957, green: 0.945, blue: 0.914) }
    public var surface: Color { theme == .night ? Color(red: 0.125, green: 0.125, blue: 0.137) : Color(red: 0.973, green: 0.965, blue: 0.937) }
    public var raised: Color { theme == .night ? Color(red: 0.161, green: 0.161, blue: 0.176) : Color(red: 0.988, green: 0.980, blue: 0.961) }
    public var wash: Color { theme == .night ? Color(red: 0.188, green: 0.188, blue: 0.204) : Color(red: 0.906, green: 0.906, blue: 0.875) }
    public var line: Color { theme == .night ? Color(red: 0.235, green: 0.235, blue: 0.251) : Color(red: 0.784, green: 0.808, blue: 0.773) }
    public var lineStrong: Color { theme == .night ? Color(red: 0.518, green: 0.518, blue: 0.545) : Color(red: 0.467, green: 0.498, blue: 0.471) }
    public var ink: Color { theme == .night ? Color(red: 0.945, green: 0.945, blue: 0.949) : Color(red: 0.125, green: 0.153, blue: 0.149) }
    public var inkMuted: Color { theme == .night ? Color(red: 0.690, green: 0.690, blue: 0.706) : Color(red: 0.318, green: 0.369, blue: 0.357) }
    public var inkFaint: Color { theme == .night ? Color(red: 0.631, green: 0.631, blue: 0.655) : Color(red: 0.349, green: 0.396, blue: 0.373) }
    public var action: Color { theme == .night ? Color(red: 0.745, green: 0.557, blue: 0.910) : Color(red: 0.675, green: 0.271, blue: 0.173) }
    public var actionSoft: Color { theme == .night ? Color(red: 0.188, green: 0.157, blue: 0.212) : Color(red: 0.953, green: 0.894, blue: 0.867) }
    public var onAction: Color { theme == .night ? Color(red: 0.098, green: 0.098, blue: 0.110) : Color(red: 1.000, green: 1.000, blue: 1.000) }
    public var sun: Color { theme == .night ? Color(red: 0.745, green: 0.557, blue: 0.910) : Color(red: 0.675, green: 0.271, blue: 0.173) }
    public var sunSoft: Color { theme == .night ? Color(red: 0.188, green: 0.157, blue: 0.212) : Color(red: 0.953, green: 0.894, blue: 0.867) }
    public var onSun: Color { theme == .night ? Color(red: 0.027, green: 0.031, blue: 0.051) : Color(red: 1.000, green: 1.000, blue: 1.000) }
    public var ok: Color { theme == .night ? Color(red: 0.310, green: 0.757, blue: 0.690) : Color(red: 0.051, green: 0.439, blue: 0.392) }
    public var okSoft: Color { theme == .night ? Color(red: 0.059, green: 0.165, blue: 0.153) : Color(red: 0.835, green: 0.929, blue: 0.910) }
    public var fail: Color { theme == .night ? Color(red: 0.949, green: 0.463, blue: 0.561) : Color(red: 0.659, green: 0.153, blue: 0.290) }
    public var failSoft: Color { theme == .night ? Color(red: 0.169, green: 0.067, blue: 0.098) : Color(red: 0.965, green: 0.863, blue: 0.886) }
    public var series1: Color { theme == .night ? Color(red: 0.310, green: 0.525, blue: 0.839) : Color(red: 0.184, green: 0.435, blue: 0.769) }
    public var series2: Color { theme == .night ? Color(red: 0.945, green: 0.945, blue: 0.949) : Color(red: 0.675, green: 0.271, blue: 0.173) }
    public var series3: Color { theme == .night ? Color(red: 0.133, green: 0.627, blue: 0.561) : Color(red: 0.102, green: 0.576, blue: 0.518) }
    public var series4: Color { theme == .night ? Color(red: 0.604, green: 0.471, blue: 0.816) : Color(red: 0.604, green: 0.420, blue: 0.769) }
    public var series5: Color { theme == .night ? Color(red: 0.929, green: 0.788, blue: 0.482) : Color(red: 0.478, green: 0.259, blue: 0.000) }
    public var series6: Color { theme == .night ? Color(red: 0.831, green: 0.361, blue: 0.494) : Color(red: 0.784, green: 0.275, blue: 0.416) }
    public var seriesContext: Color { theme == .night ? Color(red: 0.600, green: 0.600, blue: 0.624) : Color(red: 0.329, green: 0.467, blue: 0.459) }
    public init(_ theme: StrataTheme = .night) { self.theme = theme }

    // Type: Avenir Next ships with macOS and iOS. Mono: bundle DMMono-*.ttf in the app.
    public static func sans(_ size: CGFloat, _ weight: Font.Weight = .regular) -> Font { .custom("Avenir Next", size: size).weight(weight) }
    public static func mono(_ size: CGFloat, _ weight: Font.Weight = .regular) -> Font { .custom("DM Mono", size: size).weight(weight) }
    public static let space: [CGFloat] = [0, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128]
    public static let radiusSm: CGFloat = 3, radiusMd: CGFloat = 6, radiusLg: CGFloat = 14
}
