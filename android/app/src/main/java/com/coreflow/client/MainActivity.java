package com.coreflow.client;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebResourceRequest;
import android.content.Intent;
import android.net.Uri;
public class MainActivity extends Activity {
 @Override public void onCreate(Bundle b) {
  super.onCreate(b); WebView w=new WebView(this); setContentView(w);
  w.getSettings().setJavaScriptEnabled(true);
  w.getSettings().setAllowFileAccess(false);
  w.getSettings().setAllowContentAccess(false);
  w.setWebViewClient(new WebViewClient(){
   @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r){
    Uri u=r.getUrl();
    if("https".equals(u.getScheme()) && "gamingpoddagames.github.io".equals(u.getHost()) && u.getPath()!=null && u.getPath().startsWith("/CoreFlow/")) return false;
    if("https".equals(u.getScheme())) startActivity(new Intent(Intent.ACTION_VIEW,u));
    return true;
   }
  });
  w.loadUrl("https://gamingpoddagames.github.io/CoreFlow/");
 }
}
