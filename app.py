import streamlit as st
import base64
import os

st.set_page_config(page_title="Certificate Generator", layout="wide", page_icon="🎓")

# ==========================================
# 1. IMAGE LOADER
# ==========================================
def get_image_base64(filename):
    if os.path.exists(filename):
        with open(filename, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    else:
        return None

# Load Images
logo_b64 = get_image_base64("company_logo.png")
badge_b64 = get_image_base64("certified_badge.png")
fssai_b64 = get_image_base64("fssai_logo.png")
laurel_left_b64 = get_image_base64("laurel_left.png")
laurel_right_b64 = get_image_base64("laurel_right.png")
signature_b64 = get_image_base64("signature.png")

# Debug Check
missing = []
if not logo_b64: missing.append("company_logo.png")
if not badge_b64: missing.append("certified_badge.png")
if not fssai_b64: missing.append("fssai_logo.png")
if not laurel_left_b64: missing.append("laurel_left.png")
if not laurel_right_b64: missing.append("laurel_right.png")
if not signature_b64: missing.append("signature.png")

if missing:
    st.error(f"⚠️ **MISSING FILES:** Please add these to your folder: `{', '.join(missing)}`")

# ==========================================
# 2. SIDEBAR - DIMENSIONS & CONTENT
# ==========================================

# --- PAGE DIMENSIONS (New) ---
st.sidebar.header("📏 Page Dimensions")
st.sidebar.info("Defaults are set to Standard US Letter Landscape (11 x 8.5 inches).")
# 11 inches * 96 DPI = 1056px
# 8.5 inches * 96 DPI = 816px
cert_width = st.sidebar.number_input("Width (px)", value=1056, step=10, min_value=400)
cert_height = st.sidebar.number_input("Height (px)", value=816, step=10, min_value=300)

st.sidebar.markdown("---")
st.sidebar.header("📝 1. Content Details")

student_name = st.sidebar.text_input("Student Name", "Dhruv Thakare")
course_name = st.sidebar.text_input("Course Name", "Basic to Advance Cake Workshop")
date_str = st.sidebar.text_input("Date", "January 12, 2027")

with st.sidebar.expander("Organization Info"):
    presenter_text = st.sidebar.text_input("Presented By", "Dhruv Cake Bakers and Classes")
    signer_name = st.sidebar.text_input("Signer Name", "Bhavana Thakare")
    signer_title = st.sidebar.text_input("Signer Title", "Head Instructor")
    fssai_reg = st.sidebar.text_input("FSSAI No", "20723007000600")

# --- RICH TEXT DESCRIPTION ---
st.sidebar.markdown("---")
st.sidebar.write("👇 **Description (Supports HTML)**")
description_input = st.sidebar.text_area(
    "Enter Description:",
    f"for outstanding participation and dedication in the <b>Basic to Advance Cake Workshop</b>\nThe student demonstrated creativity, discipline, and excellence in professional baking and cake decoration.",
    height=150
)
description_html = description_input.replace("\n", "<br>").strip()

# ==========================================
# 3. SIDEBAR - LAYOUT CONTROLS
# ==========================================
st.sidebar.header("🎨 2. Design Adjustments")

# --- TITLE CONTROLS ---
with st.sidebar.expander("🔠 Certificate Title"):
    title_size = st.slider("Title Font Size", 40, 150, 90)
    title_top_margin = st.slider("Title Top Margin", 0, 150, 40)

# --- LOGO CONTROLS ---
with st.sidebar.expander("🖼️ Company Logo"):
    logo_width = st.slider("Logo Size (px)", 50, 300, 181)
    logo_top = st.slider("Logo Top (px)", 0, 200, 63)
    logo_left = st.slider("Logo Left (px)", 100, 400, 220)

# --- SIGNATURE CONTROLS ---
with st.sidebar.expander("✍️ Signature Section Position"):
    sig_right = st.slider("Section: Move Left/Right", 0, 200, 40)
    sig_bottom = st.slider("Section: Move Up/Down", 0, 150, 0)
    sig_name_size = st.slider("Signer Name Size", 14, 40, 24)

with st.sidebar.expander("✍️ Signature Image Controls"):
    visual_mode = st.checkbox("🎨 Visual Transform Mode", value=False, help="Enable drag-and-drop positioning (experimental)")
    sig_img_width = st.slider("Image Width (px)", 50, 400, 180)
    sig_img_left = st.slider("Image: Move Left/Right", -100, 100, 0)
    sig_img_top = st.slider("Image: Move Up/Down", -100, 100, 45)
    sig_img_rotate = st.slider("Image: Tilt/Rotation (degrees)", -45, 45, 0)
    sig_img_opacity = st.slider("Image: Opacity", 0.0, 1.0, 1.0, 0.1)

# --- BADGE CONTROLS ---
with st.sidebar.expander("🏅 Badge Settings"):
    badge_size = st.slider("Badge Size", 50, 250, 250)
    badge_up_down = st.slider("Badge Vertical Adjust", -50, 50, 0)

# --- LAUREL CONTROLS ---
with st.sidebar.expander("🌿 Laurel Watermarks"):
    laurel_opacity = st.slider("Opacity", 0.0, 1.0, 0.32)
    laurel_size = st.slider("Size (px)", 100, 500, 274)
    laurel_top = st.slider("Vertical Position", 0, 400, 226)
    laurel_side_spacing = st.slider("Side Spacing", 0, 200, 47)

# --- OTHER FONT SIZES ---
with st.sidebar.expander("🔠 Text Sizes"):
    name_size = st.slider("Student Name Size", 40, 120, 85)
    desc_size = st.slider("Description Font Size", 12, 24, 16)

# --- EXPORT QUALITY ---
with st.sidebar.expander("📥 Export Settings"):
    jpg_quality = st.slider("JPG Quality", 0.5, 1.0, 0.95, 0.05)
    jpg_scale = st.slider("JPG Resolution Scale", 1, 5, 3)

# ==========================================
# 4. HTML & CSS GENERATION
# ==========================================

google_fonts = """
<link href="https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&family=Cinzel:wght@400;700&family=Great+Vibes&family=Pinyon+Script&family=Merriweather:ital,wght@0,300;0,400;0,700;1,400&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
"""

html_structure = f"""
<!DOCTYPE html>
<html>
<head>
    {google_fonts}
    <style>
        :root {{
            --primary-red: #8b1c1c;
            --bg-white: #fdfdfd;
            --gold-gradient: linear-gradient(135deg, #BF953F 0%, #FCF6BA 25%, #B38728 50%, #FBF5B7 75%, #AA771C 100%);
            --gold-shiny: linear-gradient(135deg, 
                #D4AF37 0%,
                #F4E4C1 15%,
                #C9A961 30%,
                #FFECB3 45%,
                #B8860B 60%,
                #F0E68C 75%,
                #DAA520 90%,
                #FFD700 100%);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            background-color: #e0e0e0;
            font-family: 'Merriweather', serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px;
            margin: 0;
        }}

        /* CONTAINER - Dynamic Size based on Sidebar Inputs */
        .certificate-box {{
            position: relative;
            width: {cert_width}px; 
            height: {cert_height}px;
            background: white;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            overflow: visible;
            color: #333;
        }}

        /* BORDERS & SHAPES - All positioned INSIDE the box */
        .left-panel {{
            position: absolute; 
            left: 0; 
            top: 0; 
            bottom: 0;
            width: 180px; 
            background-color: var(--primary-red); 
            z-index: 1;
        }}

        /* Inner Border - Shiny reflective gold */
        .inner-border {{
            position: absolute; 
            top: 30px;
            left: 30px;
            right: 30px;
            bottom: 30px;
            border: 5px solid;
            border-image: var(--gold-shiny) 1;
            z-index: 2; 
            pointer-events: none;
            box-shadow: 
                inset 0 0 15px rgba(255, 215, 0, 0.3),
                0 0 15px rgba(218, 165, 32, 0.2);
        }}

        .outer-border {{
            position: absolute; 
            top: 15px; 
            bottom: 15px; 
            left: 15px; 
            right: 15px;
            border: 4px solid var(--primary-red); 
            z-index: 1; 
            pointer-events: none;
        }}

        /* Corners - Aligned with borders - top-left corner edge aligns with inner border */
        .corner-tl {{
            position: absolute; 
            top: 0; 
            left: 0; 
            width: 210px; 
            height: 210px;
            background: var(--gold-shiny);
            clip-path: polygon(0 0, 100% 0, 0 100%);
            z-index: 5;
            box-shadow: 
                inset -5px -5px 15px rgba(255, 255, 255, 0.5),
                inset 5px 5px 15px rgba(0, 0, 0, 0.1),
                0 0 20px rgba(218, 165, 32, 0.3);
        }}
        
        .corner-br-red {{
            position: absolute; 
            bottom: 0; 
            right: 0; 
            width: 0;
            height: 0;
            border-style: solid; 
            border-width: 0 0 210px 210px;
            border-color: transparent transparent var(--primary-red) transparent; 
            z-index: 3;
        }}
        
        .corner-br-gold {{
            position: absolute; 
            bottom: 0; 
            right: 0; 
            width: 175px; 
            height: 175px;
            background: var(--gold-shiny);
            clip-path: polygon(100% 0, 100% 100%, 0 100%);
            z-index: 5;
            box-shadow: 
                inset 5px 5px 15px rgba(255, 255, 255, 0.5),
                inset -5px -5px 15px rgba(0, 0, 0, 0.1),
                0 0 20px rgba(218, 165, 32, 0.3);
        }}

        /* LOGO */
        .logo-container {{
            position: absolute; 
            top: {logo_top}px; 
            left: {logo_left}px; 
            z-index: 20;
        }}
        .company-logo {{ 
            width: {logo_width}px; 
            height: auto; 
        }}

        /* WATERMARKS */
        .laurel-left {{
            position: absolute; 
            top: {laurel_top}px; 
            left: {laurel_side_spacing + 180}px;
            width: {laurel_size}px; 
            opacity: {laurel_opacity}; 
            z-index: 0;
        }}
        .laurel-right {{
            position: absolute; 
            top: {laurel_top}px; 
            right: {laurel_side_spacing}px;
            width: {laurel_size}px; 
            opacity: {laurel_opacity}; 
            z-index: 0;
        }}

        /* CONTENT */
        .content {{
            position: absolute; 
            top: 60px; 
            left: 220px; 
            right: 60px; 
            bottom: 40px;
            text-align: center; 
            z-index: 10;
        }}

        .header-title {{
            font-family: 'UnifrakturMaguntia', cursive; 
            font-size: {title_size}px; 
            color: var(--primary-red);
            margin-top: {title_top_margin}px; 
            line-height: 1;
        }}

        .sub-header {{
            font-family: 'Cinzel', serif; 
            font-size: 20px; 
            font-weight: bold;
            letter-spacing: 3px; 
            text-transform: uppercase; 
            margin-top: 15px;
            color: #AA771C;
        }}
        
        .student-name {{
            font-family: 'Great Vibes', cursive; 
            font-size: {name_size}px;
            color: var(--primary-red); 
            margin: 10px 0;
        }}
        
        .description {{
            font-size: {desc_size}px; 
            color: #444; 
            max-width: 700px;
            margin: 0 auto; 
            line-height: 1.6;
        }}
        .description b {{ color: #000; font-weight: 700; }}
        .description i {{ font-style: italic; }}

        /* FOOTER */
        .footer-area {{
            position: absolute; 
            bottom: 40px; 
            left: 0; 
            right: 0; 
            height: 150px;
            display: flex; 
            justify-content: space-between; 
            align-items: flex-end;
        }}
        .footer-left {{ 
            text-align: left; 
            width: 30%; 
        }}
        .footer-center {{ 
            text-align: center; 
            margin-bottom: {badge_up_down}px; 
            width: 30%; 
        }}
        .footer-right {{ 
            text-align: center; 
            margin-right: {sig_right}px; 
            margin-bottom: {sig_bottom}px; 
            width: 30%; 
            z-index: 20; 
        }}
        
        .badge-img {{ 
            width: {badge_size}px; 
        }}
        .signature-line {{
            border-top: 1px solid #999;
            width: 250px;
            margin: 0 auto 10px auto;
        }}
        
        .signature-img-container {{
            position: relative;
            width: 100%;
            height: 60px;
            display: flex;
            align-items: flex-end;
            justify-content: center;
            margin-bottom: 0px;
        }}
        
        .signature-img {{
            width: {sig_img_width}px;
            height: auto;
            position: relative;
            left: {sig_img_left}px;
            top: {sig_img_top}px;
            transform: rotate({sig_img_rotate}deg);
            opacity: {sig_img_opacity};
            transition: all 0.3s ease;
            cursor: {'move' if visual_mode else 'default'};
        }}
        
        {'/* Visual Transform Mode Active */' if visual_mode else ''}
        {'.signature-img:hover {{ outline: 2px dashed #2e86de; }}' if visual_mode else ''}
        
        .signature-name {{
            font-family: 'Cinzel', serif;
            font-size: {sig_name_size}px;
            color: #8B4513;
            font-weight: 600;
            margin-bottom: 8px;
            margin-top: 5px;
        }}
        
        .signature-label {{
            font-family: 'Cinzel', serif;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 2px;
            color: #AA771C;
            margin-bottom: 5px;
        }}
        
        .signature-title {{
            font-size: 11px;
            color: #999;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .fssai-box {{
            display: flex; 
            align-items: center; 
            gap: 10px; 
            margin-top: 20px;
            padding-top: 10px; 
            border-top: 1px solid #ddd;
        }}

        /* BUTTONS */
        .btn-container {{
            margin-top: 30px; 
            display: flex; 
            gap: 20px;
        }}
        .action-btn {{
            padding: 12px 25px; 
            border: none; 
            border-radius: 5px; 
            cursor: pointer;
            font-size: 16px; 
            font-weight: bold; 
            color: white;
            transition: 0.3s;
        }}
        .btn-jpg {{ background-color: #2e86de; }}
        .btn-jpg:hover {{ background-color: #0984e3; }}
        .btn-print {{ background-color: var(--primary-red); }}
        .btn-print:hover {{ background-color: #6a1515; }}

        /* PRINT SETTINGS */
        @media print {{
            @page {{ 
                size: {cert_width}px {cert_height}px;
                margin: 0;
            }}
            
            html {{
                width: {cert_width}px;
                height: {cert_height}px;
            }}
            
            body {{ 
                background: white !important;
                margin: 0 !important;
                padding: 0 !important;
                width: {cert_width}px;
                height: {cert_height}px;
                overflow: hidden;
            }}
            
            .certificate-box {{ 
                box-shadow: none !important;
                margin: 0 !important;
                width: {cert_width}px !important;
                height: {cert_height}px !important;
                page-break-after: avoid;
                position: relative;
                overflow: visible !important;
            }}
            
            .btn-container {{ 
                display: none !important; 
            }}
            
            /* Ensure all decorative elements print */
            .left-panel,
            .corner-tl,
            .corner-br-red,
            .corner-br-gold,
            .inner-border,
            .outer-border {{
                -webkit-print-color-adjust: exact !important;
                print-color-adjust: exact !important;
                color-adjust: exact !important;
            }}
        }}
    </style>
</head>
<body>

    <div class="certificate-box" id="cert-to-print">
        
        <div class="left-panel"></div>
        <div class="outer-border"></div>
        <div class="inner-border"></div>
        <div class="corner-tl"></div>
        <div class="corner-br-red"></div>
        <div class="corner-br-gold"></div>

        <img src="data:image/png;base64,{laurel_left_b64}" class="laurel-left" crossorigin="anonymous">
        <img src="data:image/png;base64,{laurel_right_b64}" class="laurel-right" crossorigin="anonymous">

        <div class="logo-container">
            <img src="data:image/png;base64,{logo_b64}" class="company-logo" crossorigin="anonymous">
        </div>

        <div class="content">
            <div class="header-title">Certificate</div>
            <div class="sub-header">OF ACHIEVEMENT</div>

            <p style="font-style:italic; margin-top:30px;">This certificate is proudly presented to:</p>
            <div class="student-name">{student_name}</div>
            
            <div class="description">{description_html}</div>

            <div class="footer-area">
                <div class="footer-left">
                    <div style="color:#8b1c1c; font-weight:bold;">Presented by:</div>
                    <div>{presenter_text}</div>
                    <div style="font-size:14px; margin-top:5px;">{date_str}</div>

                    <div class="fssai-box">
                        <img src="data:image/png;base64,{fssai_b64}" style="height:35px;" crossorigin="anonymous">
                        <div style="font-size:11px; font-weight:bold;">Lic. No.<br>{fssai_reg}</div>
                    </div>
                </div>

                <div class="footer-center">
                    <img src="data:image/png;base64,{badge_b64}" class="badge-img" crossorigin="anonymous">
                </div>

                <div class="footer-right">
                    <div class="signature-img-container">
                        <img src="data:image/png;base64,{signature_b64}" class="signature-img" crossorigin="anonymous">
                    </div>
                    <div class="signature-line"></div>
                    <div class="signature-name">{signer_name}</div>
                    <div class="signature-label">AUTHORIZED SIGNATURE</div>
                    <div class="signature-title">{signer_title}</div>
                </div>
            </div>
        </div>
    </div>

    <div class="btn-container">
        <button class="action-btn btn-jpg" onclick="downloadJPG()">🖼️ Download as JPG</button>
        <button class="action-btn btn-print" onclick="window.print()">🖨️ Print / Save PDF</button>
    </div>

    <script>
        // Visual Transform Mode - Interactive Controls
        {f'''
        const visualMode = {str(visual_mode).lower()};
        if (visualMode) {{
            const sigImg = document.querySelector('.signature-img');
            let isDragging = false;
            let startX, startY, startLeft, startTop;
            
            sigImg.addEventListener('mousedown', function(e) {{
                isDragging = true;
                startX = e.clientX;
                startY = e.clientY;
                const style = window.getComputedStyle(sigImg);
                startLeft = parseInt(style.left) || 0;
                startTop = parseInt(style.top) || 0;
                e.preventDefault();
            }});
            
            document.addEventListener('mousemove', function(e) {{
                if (!isDragging) return;
                const dx = e.clientX - startX;
                const dy = e.clientY - startY;
                sigImg.style.left = (startLeft + dx) + 'px';
                sigImg.style.top = (startTop + dy) + 'px';
            }});
            
            document.addEventListener('mouseup', function() {{
                if (isDragging) {{
                    isDragging = false;
                    const finalLeft = parseInt(sigImg.style.left) || 0;
                    const finalTop = parseInt(sigImg.style.top) || 0;
                    console.log('New Position - Left:', finalLeft, 'Top:', finalTop);
                    alert('Signature moved! Update sliders to:\\nLeft/Right: ' + finalLeft + '\\nUp/Down: ' + finalTop);
                }}
            }});
            
            // Rotation with mouse wheel
            sigImg.addEventListener('wheel', function(e) {{
                if (e.shiftKey) {{
                    e.preventDefault();
                    const currentRotate = sigImg.style.transform.match(/rotate\\((.+?)deg\\)/);
                    let rotation = currentRotate ? parseFloat(currentRotate[1]) : 0;
                    rotation += e.deltaY > 0 ? -1 : 1;
                    sigImg.style.transform = 'rotate(' + rotation + 'deg)';
                    console.log('Rotation:', rotation);
                }}
            }});
        }}
        ''' if visual_mode else ''}
        
        function downloadJPG() {{
            const element = document.getElementById("cert-to-print");
            
            // Show loading indicator
            const btn = event.target;
            const originalText = btn.innerText;
            btn.innerText = "⏳ Generating...";
            btn.disabled = true;
            
            // Wait for fonts to load
            document.fonts.ready.then(() => {{
                setTimeout(() => {{
                    // Capture exact certificate dimensions
                    html2canvas(element, {{
                        scale: {jpg_scale},
                        useCORS: true,
                        allowTaint: true,
                        backgroundColor: "#ffffff",
                        logging: false,
                        width: {cert_width},
                        height: {cert_height},
                        windowWidth: {cert_width},
                        windowHeight: {cert_height},
                        x: 0,
                        y: 0,
                        scrollX: 0,
                        scrollY: -window.scrollY,
                        foreignObjectRendering: false,
                        imageTimeout: 0
                    }}).then(canvas => {{
                        // Download
                        const link = document.createElement('a');
                        link.download = '{student_name.replace(" ", "_")}_Certificate.jpg';
                        link.href = canvas.toDataURL('image/jpeg', {jpg_quality});
                        link.click();
                        
                        btn.innerText = originalText;
                        btn.disabled = false;
                    }}).catch(err => {{
                        console.error('Error generating JPG:', err);
                        alert('Failed to generate JPG. Please try Print/PDF instead.');
                        btn.innerText = originalText;
                        btn.disabled = false;
                    }});
                }}, 1000);
            }});
        }}
    </script>

</body>
</html>
"""

st.components.v1.html(html_structure, height=1000, scrolling=True)