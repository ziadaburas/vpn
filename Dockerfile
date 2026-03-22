# استخدام نسخة Alpine لكونها خفيفة جداً وسريعة
FROM alpine:latest

# تثبيت WireGuard وأدوات الشبكة وبايثون
RUN apk add --no-cache \
    wireguard-tools \
    iproute2 \
    iptables \
    python3

# إنشاء مسار العمل
WORKDIR /app

# نسخ السكربتات إلى داخل الحاوية
COPY status_server.py /app/status_server.py
COPY start.sh /app/start.sh
COPY wg0.conf /etc/wireguard/wg0.conf

# إعطاء صلاحية التنفيذ للسكربت
RUN chmod +x /app/start.sh

# فتح منفذ WireGuard (UDP) ومنفذ فحص الحالة (TCP)
EXPOSE 51820/udp
EXPOSE 8080/tcp

# الأمر الذي سيتم تنفيذه عند تشغيل الحاوية
CMD ["/app/start.sh"]
