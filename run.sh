#!/bin/bash
# ═══════════════════════════════════════════
# اسکریپت اجرای خودکار کراولر ترب
# هر ۱۰ ساعت ری‌استارت | بعد crash خودکار ادامه
# ═══════════════════════════════════════════

CRAWLER_DIR="/opt/torob-crawler"
LOG="$CRAWLER_DIR/data/restart.log"

while true; do
    echo "$(date '+%Y-%m-%d %H:%M:%S') — شروع کراولر" >> "$LOG"
    
    # کشتن xray های قبلی
    pkill -9 -f xray 2>/dev/null
    sleep 2
    
    # تنظیم حداکثر فایل‌های باز
    ulimit -n 65535
    
    # اجرا با حداکثر ۱۰ ساعت
    cd "$CRAWLER_DIR"
    timeout 10h python3 crawler_pro.py
    EXIT_CODE=$?
    
    if [ $EXIT_CODE -eq 124 ]; then
        echo "$(date '+%Y-%m-%d %H:%M:%S') — timeout 10h → ری‌استارت" >> "$LOG"
    else
        echo "$(date '+%Y-%m-%d %H:%M:%S') — خروج کد $EXIT_CODE → ری‌استارت" >> "$LOG"
    fi
    
    # صبر قبل ری‌استارت
    sleep 10
done
