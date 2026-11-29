import os
from PIL import Image, ImageDraw, ImageFont

def create_line_dual_icon():
    # 畫布大小：512x512 高解析度
    size = (512, 512)
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 1. 繪製底部圓角矩形主背景 (LINE 經典品牌綠色 #06C755)
    bg_color = (6, 199, 85, 255)
    border_radius = 110
    draw.rounded_rectangle([20, 20, 492, 492], radius=border_radius, fill=bg_color)

    # 2. 繪製精緻的「雙對話框」象徵雙開
    # 後方對話框 (略微偏右上，顏色為較深沉的高質感墨綠色，並帶有微透明陰影感)
    back_bubble_color = (3, 130, 55, 240)
    draw.rounded_rectangle([150, 80, 430, 320], radius=50, fill=back_bubble_color)
    # 後方對話框的小尾巴
    draw.polygon([(360, 310), (410, 370), (330, 320)], fill=back_bubble_color)

    # 前方對話框 (主對話框，純白底色，象徵清爽與第一主帳號)
    front_bubble_color = (255, 255, 255, 255)
    draw.rounded_rectangle([70, 150, 370, 410], radius=55, fill=front_bubble_color)
    # 前方對話框的小尾巴
    draw.polygon([(130, 400), (90, 460), (180, 405)], fill=front_bubble_color)

    # 3. 嘗試載入系統清晰字型，在兩個對話框內分別標註「1」與「2」或「雙開」
    font_path = "C:/Windows/Fonts/msjhbd.ttc" # 微軟正黑體粗體
    if not os.path.exists(font_path):
        font_path = "C:/Windows/Fonts/arialbd.ttf"
    if not os.path.exists(font_path):
        font_path = None

    try:
        font_num1 = ImageFont.truetype(font_path, 110) if font_path else ImageFont.load_default()
        font_num2 = ImageFont.truetype(font_path, 100) if font_path else ImageFont.load_default()
        font_badge = ImageFont.truetype(font_path, 42) if font_path else ImageFont.load_default()
    except Exception:
        font_num1 = ImageFont.load_default()
        font_num2 = ImageFont.load_default()
        font_badge = ImageFont.load_default()

    # 在前方白色對話框中繪製綠色的「1」
    draw.text((220, 280), "1", fill=bg_color, font=font_num1, anchor="mm")

    # 在後方深綠對話框中繪製白色的「2」
    draw.text((345, 195), "2", fill=(255, 255, 255, 230), font=font_num2, anchor="mm")

    # 4. 右下角金色/鮮亮黃色「雙開 (DUAL / ×2)」徽章
    badge_rect = [270, 350, 480, 440]
    draw.rounded_rectangle(badge_rect, radius=30, fill=(255, 204, 0, 255), outline=(255, 255, 255, 255), width=6)
    draw.text((375, 395), "雙開", fill=(30, 30, 30, 255), font=font_badge, anchor="mm")

    # 輸出目錄
    output_dir = r"f:\雜記\LINE一鍵雙開分享工具"
    os.makedirs(output_dir, exist_ok=True)

    png_path = os.path.join(output_dir, "LINE雙開圖示.png")
    ico_path = os.path.join(output_dir, "LINE雙開圖示.ico")

    # 儲存高畫質 PNG
    img.save(png_path, format="PNG")
    print(f"PNG 已成功生成: {png_path}")

    # 儲存多尺寸複合 ICO 圖示 (包含 16x16, 32x32, 48x48, 64x64, 128x128, 256x256)
    icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    img.save(ico_path, format="ICO", sizes=icon_sizes)
    print(f"ICO 已成功生成: {ico_path}")

if __name__ == "__main__":
    create_line_dual_icon()
