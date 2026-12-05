package id.kampungtahu.fullgame;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/**
 * Offline prototype. All visible graphics and buttons come from the source videos; Level 1 uses the supplied cheerful WAV sound effects.
 * Hit regions are transparent elements in the embedded game page; no new visual widgets are drawn.
 * For full release, physical-device validation of HTML5 MP4 seeking is mandatory.
 */
public final class MainActivity extends Activity {
    private WebView game;
    private void immersive() {
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION |
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_LAYOUT_STABLE |
            View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
    @Override public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        immersive();
        game = new WebView(this);
        game.setBackgroundColor(0xFF000000);
        game.setWebViewClient(new WebViewClient());
        game.setWebChromeClient(new WebChromeClient());
        WebSettings settings = game.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setDefaultTextEncodingName("UTF-8");
        setContentView(game);
        game.loadUrl("file:///android_asset/index.html");
    }
    @Override public void onBackPressed() {
        if(game!=null) game.evaluateJavascript("window.KampungTahu && window.KampungTahu.back()", null);
        else super.onBackPressed();
    }
    @Override protected void onPause() {
        super.onPause();
        if(game!=null) { game.evaluateJavascript("window.KampungTahu && window.KampungTahu.pauseVideo()", null); game.onPause(); }
    }
    @Override protected void onResume() {
        super.onResume(); immersive(); if(game!=null) {
            game.onResume();
            game.evaluateJavascript("window.KampungTahu && window.KampungTahu.resumeVideo()", null);
        }
    }
    @Override public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus); if(hasFocus) immersive();
    }
    @Override protected void onDestroy(){ if(game!=null){game.destroy();game=null;}super.onDestroy(); }
}
