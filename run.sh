#!/bin/bash
# ═══════════════════════════════════════
# 🛒 کراولر حرفه‌ای ترب — اسکریپت اجرا
# ═══════════════════════════════════════

set -e
cd "$(dirname "$0")"

# رنگ‌ها
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}"
echo "═══════════════════════════════════════════"
echo "  🛒  کراولر حرفه‌ای ترب — نصب و اجرا"
echo "═══════════════════════════════════════════"
echo -e "${NC}"

# ── ۱. نصب وابستگی‌ها ──
echo -e "${YELLOW}[1/4] بررسی وابستگی‌ها...${NC}"
pip install requests --quiet 2>/dev/null || pip install requests --break-system-packages --quiet 2>/dev/null
echo -e "${GREEN}  ✅ requests${NC}"

# ── ۲. بررسی Xray ──
echo -e "${YELLOW}[2/4] بررسی Xray...${NC}"
XRAY_DIR="$(pwd)/xray"
XRAY_BIN="$XRAY_DIR/xray"

if [ ! -f "$XRAY_BIN" ]; then
    echo -e "  📥 دانلود Xray..."
    mkdir -p "$XRAY_DIR"

    # تشخیص سیستم عامل و معماری
    OS=$(uname -s | tr '[:upper:]' '[:lower:]')
    ARCH=$(uname -m)

    case "$ARCH" in
        x86_64|amd64) ARCH="64" ;;
        aarch64|arm64) ARCH="arm64-v8a" ;;
        armv7*) ARCH="arm32-v7a" ;;
        *) echo "معماری ناشناخته: $ARCH"; exit 1 ;;
    esac

    case "$OS" in
        linux) PLATFORM="linux" ;;
        darwin) PLATFORM="macos" ;;
        *) echo "سیستم عامل ناشناخته: $OS"; exit 1 ;;
    esac

    XRAY_URL="https://github.com/XTLS/Xray-core/releases/latest/download/Xray-${PLATFORM}-${ARCH}.zip"
    echo "  🔗 $XRAY_URL"

    curl -sL "$XRAY_URL" -o "$XRAY_DIR/xray.zip"
    cd "$XRAY_DIR"
    unzip -qo xray.zip
    rm -f xray.zip
    chmod +x xray
    cd ..

    echo -e "${GREEN}  ✅ Xray نصب شد${NC}"
else
    echo -e "${GREEN}  ✅ Xray موجود${NC}"
fi

# ── ۳. ساخت دایرکتوری‌ها ──
echo -e "${YELLOW}[3/4] آماده‌سازی...${NC}"
mkdir -p data
echo -e "${GREEN}  ✅ آماده${NC}"

# ── ۴. انتخاب حالت ──
echo ""
echo -e "${CYAN}انتخاب حالت اجرا:${NC}"
echo "  1) 🚀 اجرای کامل (کراولر + پروکسی)"
echo "  2) 🛒 فقط کراولر (بدون پروکسی)"
echo "  3) 🔒 فقط تست پروکسی"
echo "  4) 📊 وضعیت پروکسی"
echo "  5) 🔄 ریست وضعیت کراول (شروع از اول)"
echo ""
read -p "  ➜ " CHOICE

case "$CHOICE" in
    1)
        echo -e "\n${GREEN}🚀 شروع کراولر + پروکسی...${NC}\n"
        python3 crawler_pro.py
        ;;
    2)
        echo -e "\n${GREEN}🛒 شروع کراولر بدون پروکسی...${NC}\n"
        # غیرفعال کردن پروکسی
        USE_PROXY=false python3 -c "
import crawler_pro
crawler_pro.USE_PROXY = False
crawler_pro.main()
"
        ;;
    3)
        echo -e "\n${GREEN}🔒 تست پروکسی...${NC}\n"
        python3 proxy_manager.py --test
        ;;
    4)
        echo -e "\n${GREEN}📊 وضعیت پروکسی:${NC}\n"
        python3 proxy_manager.py --status
        ;;
    5)
        echo -e "\n${YELLOW}🔄 ریست وضعیت...${NC}"
        rm -f data/crawl_state.json
        echo -e "${GREEN}  ✅ وضعیت ریست شد${NC}"
        ;;
    *)
        echo "انتخاب نامعتبر"
        exit 1
        ;;
esac
