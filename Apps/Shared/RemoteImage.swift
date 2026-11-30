import MatineKit
import SwiftUI

/// A server image that arrives without a pop: its BlurHash shows at once and
/// the real image fades in over it.
struct RemoteImage<Fallback: View>: View {
    let url: URL?
    let blurHash: String?
    @ViewBuilder var fallback: () -> Fallback
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        AsyncImage(url: url, transaction: Transaction(animation: reduceMotion ? nil : .easeOut(duration: 0.25))) { phase in
            ZStack {
                preview
                if let image = phase.image {
                    Self.fill(image).transition(.opacity)
                } else if case .failure = phase {
                    fallback()
                }
            }
        }
    }

    /// An image filling the space it is given, never growing it: the clear
    /// base takes the proposed size and the picture is cropped to it.
    private static func fill(_ image: Image) -> some View {
        Color.clear.overlay { image.resizable().scaledToFill() }.clipped()
    }

    @ViewBuilder private var preview: some View {
        if let blurHash, let image = BlurImage.image(blurHash) {
            Self.fill(image)
        } else {
            Rectangle().fill(.quaternary)
        }
    }
}
