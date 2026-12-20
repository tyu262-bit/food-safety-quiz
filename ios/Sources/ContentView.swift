import SwiftUI
import WebKit

/// 앱 번들에 포함된 web/index.html 을 오프라인으로 로드하는 WKWebView 래퍼.
/// - websiteDataStore = .default() → 푼 기록(localStorage fsq.v1.*)이 앱 재실행 후에도 유지됨
/// - 외부 http/https 링크는 Safari로 열기
struct ContentView: UIViewRepresentable {
    func makeCoordinator() -> Coordinator { Coordinator() }

    func makeUIView(context: Context) -> WKWebView {
        let configuration = WKWebViewConfiguration()
        configuration.websiteDataStore = .default()
        configuration.allowsInlineMediaPlayback = true
        configuration.defaultWebpagePreferences.allowsContentJavaScript = true

        let webView = WKWebView(frame: .zero, configuration: configuration)
        webView.navigationDelegate = context.coordinator
        webView.uiDelegate = context.coordinator
        webView.allowsBackForwardNavigationGestures = false
        webView.allowsLinkPreview = false
        webView.scrollView.contentInsetAdjustmentBehavior = .never
        webView.scrollView.bounces = true
        webView.isOpaque = false

        let bg = UIColor { trait in
            trait.userInterfaceStyle == .dark
                ? UIColor(red: 0x10 / 255.0, green: 0x11 / 255.0, blue: 0x14 / 255.0, alpha: 1)
                : UIColor(red: 0xF6 / 255.0, green: 0xF7 / 255.0, blue: 0xF9 / 255.0, alpha: 1)
        }
        webView.backgroundColor = bg
        webView.scrollView.backgroundColor = bg

        if let indexURL = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "web") {
            webView.loadFileURL(indexURL, allowingReadAccessTo: indexURL.deletingLastPathComponent())
        } else if let indexURL = Bundle.main.url(forResource: "index", withExtension: "html") {
            webView.loadFileURL(indexURL, allowingReadAccessTo: Bundle.main.bundleURL)
        }

        return webView
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    final class Coordinator: NSObject, WKNavigationDelegate, WKUIDelegate {
        private func isExternalWebURL(_ url: URL) -> Bool {
            guard let scheme = url.scheme?.lowercased() else { return false }
            return scheme == "http" || scheme == "https"
        }

        private func openExternally(_ url: URL) {
            guard let scheme = url.scheme?.lowercased() else { return }
            if scheme == "http" || scheme == "https" || scheme == "mailto" || scheme == "tel" {
                UIApplication.shared.open(url)
            }
        }

        func webView(_ webView: WKWebView,
                     decidePolicyFor navigationAction: WKNavigationAction,
                     decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
            guard let url = navigationAction.request.url else {
                decisionHandler(.allow)
                return
            }
            // 외부 웹 링크는 항상 Safari로 (앱 내 WebView가 외부 페이지에 갇히지 않도록)
            if isExternalWebURL(url) {
                UIApplication.shared.open(url)
                decisionHandler(.cancel)
                return
            }
            if let scheme = url.scheme?.lowercased(),
               scheme != "file" && scheme != "about" && scheme != "data" && scheme != "blob" {
                // prompt: 등 앱 내부에서 처리할 수 없는 스킴은 무시
                decisionHandler(.cancel)
                return
            }
            decisionHandler(.allow)
        }

        // target="_blank" 등 새 창 요청 → Safari로
        func webView(_ webView: WKWebView,
                     createWebViewWith configuration: WKWebViewConfiguration,
                     for navigationAction: WKNavigationAction,
                     windowFeatures: WKWindowFeatures) -> WKWebView? {
            if let url = navigationAction.request.url {
                openExternally(url)
            }
            return nil
        }
    }
}
