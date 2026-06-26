package org.rememberbday.rememberbday;

import android.content.Intent;
import android.content.Context;
import org.kivy.android.PythonService;
import org.kivy.android.PythonServiceIntent;


public class ServiceNetservice extends PythonService {
    

    @Override
    protected int getServiceId() {
        return 1;
    }

    static private void _start(Context ctx, String smallIconName,
                               String contentTitle, String contentText,
                               String pythonServiceArgument) {
        Intent intent = getDefaultIntent(ctx, smallIconName, contentTitle,
            contentText, pythonServiceArgument);
        ctx.startService(intent);
    }

    static public void start(Context ctx, String pythonServiceArgument) {
        _start(ctx, "", "RememberBday", "Netservice", pythonServiceArgument);
    }

    static public void start(Context ctx, String smallIconName,
                             String contentTitle, String contentText,
                             String pythonServiceArgument) {
        _start(ctx, smallIconName, contentTitle, contentText, pythonServiceArgument);
    }

    static public Intent getDefaultIntent(Context ctx, String smallIconName,
                                          String contentTitle, String contentText,
                                          String pythonServiceArgument) {
        return PythonServiceIntent.build(
            ctx,
            ServiceNetservice.class,
            "notification_manager.py",
            "RememberBday",
            "NetService",
            "false",
            pythonServiceArgument,
            smallIconName,
            contentTitle,
            contentText);
    }

    @Override
    protected Intent getThisDefaultIntent(Context ctx, String pythonServiceArgument) {
        return ServiceNetservice.getDefaultIntent(ctx, "", "", "",
            pythonServiceArgument);
    }

    static public void stop(Context ctx) {
        PythonServiceIntent.stop(ctx, ServiceNetservice.class);
    }
}