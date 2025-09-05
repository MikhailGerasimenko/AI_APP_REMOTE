import SwiftUI
import ReplayKit

@main
struct ScreenQAApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}

struct ContentView: View {
    @State private var answers: [AnswerPair] = SharedStore.shared.loadAnswers()
    @State private var apiKey: String = SharedStore.shared.getOpenAIKey() ?? ""

    var body: some View {
        VStack(spacing: 16) {
            Text("Screen Q&A iOS").font(.title2).bold()

            BroadcastPicker()
                .frame(width: 280, height: 50)

            HStack {
                SecureField("OpenAI API Key", text: $apiKey)
                    .textFieldStyle(RoundedBorderTextFieldStyle())
                Button("Сохранить") {
                    SharedStore.shared.setOpenAIKey(apiKey)
                }
            }.padding(.horizontal)

            List(answers) { pair in
                VStack(alignment: .leading, spacing: 8) {
                    Text("Q: \(pair.question)").font(.headline)
                    Text("A: \(pair.answer)")
                        .font(.body)
                        .foregroundStyle(.primary)
                        .opacity(0.92)
                }
            }
            .overlay(
                Text(answers.isEmpty ? "Ответов пока нет. Запустите трансляцию и откройте страницу с вопросами." : "")
                    .foregroundStyle(.secondary)
            )

            Button("Обновить") {
                answers = SharedStore.shared.loadAnswers()
            }
        }
        .padding()
        .background(Color.black.opacity(0.05))
    }
}

struct BroadcastPicker: UIViewRepresentable {
    func makeUIView(context: Context) -> some UIView {
        let picker = RPSystemBroadcastPickerView(frame: .zero)
        picker.preferredExtension = "com.example.ScreenQABroadcast"
        picker.showsMicrophoneButton = false
        return picker
    }

    func updateUIView(_ uiView: UIViewType, context: Context) {}
} 