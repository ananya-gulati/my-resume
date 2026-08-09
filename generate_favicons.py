import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_favicon():
    # Size 512x512 for high resolution base
    size = 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Draw rounded dark navy/slate square background
    bg_color = (11, 15, 23, 255) # Deep navy black #0B0F17
    border_color = (0, 242, 254, 180) # Glowing Cyan accent #00F2FE
    
    # Rounded rect
    radius = 110
    draw.rounded_rectangle([10, 10, size - 10, size - 10], radius=radius, fill=bg_color, outline=border_color, width=12)

    # Load system font or fall back
    try:
        font_main = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 220, index=1)
        font_sub = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 130, index=1)
    except Exception:
        font_main = ImageFont.load_default()
        font_sub = font_main

    # Draw stylized < AG /> logo text inside
    # Accent brackets < /> in cyan, "AG" in white
    # Bracket <
    draw.text((65, 130), "<", fill=(0, 242, 254), font=font_main)
    # AG
    draw.text((160, 140), "AG", fill=(255, 255, 255), font=font_main)
    # />
    draw.text((360, 130), "/>", fill=(79, 172, 254), font=font_main)

    # Save 512x512 master
    img.save("favicon-512x512.png")

    # Generate resized variations
    icon_32 = img.resize((32, 32), Image.Resampling.LANCZOS)
    icon_32.save("favicon-32x32.png")
    icon_32.save("favicon.png")

    icon_192 = img.resize((192, 192), Image.Resampling.LANCZOS)
    icon_192.save("favicon-192x192.png")

    apple_touch = img.resize((180, 180), Image.Resampling.LANCZOS)
    apple_touch.save("apple-touch-icon.png")

    # ICO format contains multiple sizes
    img.save("favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("Favicon files generated successfully.")

def create_og_image():
    width = 1200
    height = 630
    card = Image.new("RGBA", (width, height), (11, 15, 23, 255))
    draw = ImageDraw.Draw(card)

    # Decorative background glow circles
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse([700, -100, 1300, 500], fill=(0, 242, 254, 40))
    glow_draw.ellipse([50, 300, 550, 800], fill=(79, 172, 254, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    card = Image.alpha_composite(card, glow)
    draw = ImageDraw.Draw(card)

    # Outer border accent
    draw.rectangle([0, 0, width - 1, height - 1], outline=(0, 242, 254, 100), width=4)

    # Profile photo positioning
    if os.path.exists("profile.png"):
        profile_img = Image.open("profile.png").convert("RGBA")
        # Resize to 340x340
        p_size = 340
        profile_img = profile_img.resize((p_size, p_size), Image.Resampling.LANCZOS)
        
        # Mask into rounded square
        mask = Image.new("L", (p_size, p_size), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.rounded_rectangle([0, 0, p_size, p_size], radius=40, fill=255)
        
        # Border behind profile photo
        border_size = p_size + 12
        p_border = Image.new("RGBA", (border_size, border_size), (0, 0, 0, 0))
        p_border_draw = ImageDraw.Draw(p_border)
        p_border_draw.rounded_rectangle([0, 0, border_size, border_size], radius=44, fill=(0, 242, 254, 200))
        
        card.paste(p_border, (80, 140), p_border)
        card.paste(profile_img, (86, 146), mask)

    # Load fonts
    try:
        font_name = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 64, index=1)
        font_title = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 36, index=1)
        font_desc = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 26, index=0)
        font_badge = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 22, index=1)
    except Exception:
        font_name = ImageFont.load_default()
        font_title = font_name
        font_desc = font_name
        font_badge = font_name

    # Draw typography
    draw = ImageDraw.Draw(card)
    text_x = 470

    # Badge top
    draw.rounded_rectangle([text_x, 130, text_x + 360, 170], radius=20, fill=(0, 242, 254, 25), outline=(0, 242, 254, 180), width=1)
    draw.text((text_x + 22, 138), "OFFICIAL PERSONAL PORTFOLIO", fill=(0, 242, 254), font=font_badge)

    # Name
    draw.text((text_x, 195), "Ananya Gulati", fill=(255, 255, 255), font=font_name)

    # Subtitle / Role
    draw.text((text_x, 280), "AI-First Principal Software Engineer", fill=(79, 172, 254), font=font_title)

    # Short Bio
    bio_line1 = "Specializing in Scalable Backend Systems,"
    bio_line2 = "Distributed Microservices & Architectural Design."
    draw.text((text_x, 340), bio_line1, fill=(180, 195, 210), font=font_desc)
    draw.text((text_x, 375), bio_line2, fill=(180, 195, 210), font=font_desc)

    # Tech Pills / Badges
    badges = ["Distributed Systems", "AI Architecture", "Cloud Infrastructure"]
    bx = text_x
    by = 440
    for badge_text in badges:
        # Calculate width
        bbox = draw.textbbox((0, 0), badge_text, font=font_badge)
        tw = bbox[2] - bbox[0]
        pad = 28
        pw = tw + pad
        draw.rounded_rectangle([bx, by, bx + pw, by + 40], radius=12, fill=(20, 30, 48, 255), outline=(50, 70, 100, 255), width=1)
        draw.text((bx + 14, by + 9), badge_text, fill=(220, 235, 255), font=font_badge)
        bx += pw + 15

    # Footer domain
    draw.text((text_x, 520), "https://www.ananyagulati.me", fill=(0, 242, 254), font=font_title)

    card.save("og-image.png")
    print("Open Graph social image (og-image.png) generated successfully.")

if __name__ == "__main__":
    create_favicon()
    create_og_image()
