import MatineKit
import SwiftUI

/// Why a PIN didn't open, as the line under the dots. Nil means it opened.
struct PinRefusal {
    let text: Text

    init?(_ outcome: PinGate.Outcome?) {
        switch outcome {
        case .open:
            return nil
        case .wrong(let left):
            text = Text("PIN incorrecto. Quedan \(left) intentos.").foregroundStyle(.red)
        case .locked(let until):
            // "dentro de 5 minutos": no "a las 1:05" agreement to get wrong.
            text = Text("Demasiados intentos. Prueba de nuevo dentro de \(until, style: .relative).").foregroundStyle(.red)
        case nil:
            text = Text("No se ha podido comprobar el PIN.").foregroundStyle(.red)
        }
    }
}
