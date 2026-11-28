package __PACKAGE__;
import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.view.View;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
public class MainActivity extends Activity {
 private WebView web;
 private static final String START_URL = "__URL__";
 private static final String ACCENT = "__THEME__";
 private static final boolean FULLSCREEN = __FULLSCREEN__;
 @Override public void onCreate(Bundle state) {
  super.onCreate(state);
  if(FULLSCREEN) getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_STABLE);
  getWindow().setStatusBarColor(Color.parseColor(ACCENT));
  web=new WebView(this); setContentView(web);
  WebSettings s=web.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
  web.setWebViewClient(new WebViewClient()); web.setWebChromeClient(new WebChromeClient());
  if(state==null) web.loadUrl(START_URL); else web.restoreState(state);
 }
 @Override public void onBackPressed(){if(web!=null&&web.canGoBack())web.goBack();else super.onBackPressed();}
 @Override protected void onDestroy(){if(web!=null)web.destroy();super.onDestroy();}
}
