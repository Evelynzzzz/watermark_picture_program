# 这是一个简单的Python程序，用于批量给图片添加“Paul”水印
# 需要安装Pillow库，如果没有安装，请运行: pip install pillow

from PIL import Image, ImageDraw, ImageFont
import os

# 定义输入和输出文件夹
input_folder = 'images'
output_folder = 'output'

# 检查输出文件夹是否存在，不存在则创建
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 遍历输入文件夹中的所有文件
for filename in os.listdir(input_folder):
    # 检查是否是图片文件（支持jpg, png, jpeg等）
    if filename.lower().endswith(('.jpg', '.png', '.jpeg', '.bmp', '.gif')):
        # 构建完整路径
        input_path = os.path.join(input_folder, filename)
        # 输出文件名前面加“processed_”
        name, ext = os.path.splitext(filename)
        output_filename = f"processed_{name}{ext}"
        output_path = os.path.join(output_folder, output_filename)
        
        try:
            # 打开图片文件
            original_image = Image.open(input_path)
            original_mode = original_image.mode
            image = original_image.convert("RGBA")

            # 准备字体
            base_font_size = max(int(min(image.size) / 8 * 0.4), 16)
            try:
                font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", base_font_size)
            except:
                try:
                    font = ImageFont.truetype(None, base_font_size)
                except:
                    font = ImageFont.load_default()

            text = "PAUL"
            text = text.upper()
            bbox = font.getbbox(text)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]

            # 创建比原图更大的透明画布，避免旋转裁剪
            overlay_size = (image.width * 2, image.height * 2)
            watermark_layer = Image.new("RGBA", overlay_size, (0, 0, 0, 0))
            overlay_draw = ImageDraw.Draw(watermark_layer)

            # 计算间距和透明度
            spacing = max(int(max(text_width, text_height) * 1.5), 80)
            fill_color = (255, 255, 255, 90)

            # 平铺绘制文字
            for y in range(0, overlay_size[1], spacing):
                for x in range(0, overlay_size[0], spacing):
                    overlay_draw.text((x, y), text, font=font, fill=fill_color)

            # 旋转水印图层，营造斜向效果
            rotated_layer = watermark_layer.rotate(-30, expand=True)

            # 裁剪回与原图相同的大小
            left = (rotated_layer.width - image.width) // 2
            top = (rotated_layer.height - image.height) // 2
            watermark_cropped = rotated_layer.crop((left, top, left + image.width, top + image.height))

            # 合成水印
            composited = Image.alpha_composite(image, watermark_cropped)

            # 恢复原始模式
            if original_mode != "RGBA":
                composited = composited.convert(original_mode)

            # 保存图片
            composited.save(output_path)

            print(f"水印添加完成：{filename}")
        
        except Exception as e:
            print(f"处理 {filename} 时出错：{e}")

print("所有图片处理完成！")
