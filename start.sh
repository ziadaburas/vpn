#!/bin/sh

# تفعيل IP Forwarding (ضروري لعمل الـ VPN كوسيط)
sysctl -w net.ipv4.ip_forward=1

# تشغيل واجهة WireGuard (بافتراض أن ملف الإعداد اسمه wg0.conf)
echo "Starting WireGuard..."
wg-quick up wg0

# تشغيل خادم الـ HTTP في الواجهة الأمامية (Foreground)
echo "Starting Status Server..."
python3 /app/status_server.py
