from PIL import Image, ImageDraw, ImageFont


def draw_text_block(draw: ImageDraw.ImageDraw, top_left: tuple[int, int], width: int, header: str, lines: list[str]):
    x, y = top_left
    padding = 10
    line_height = 18
    header_height = 22
    total_height = header_height + padding + len(lines) * line_height + padding
    rect = [x, y, x + width, y + total_height]
    draw.rectangle(rect, fill=(255, 255, 255), outline=(0, 0, 0), width=2)
    # Header bar
    draw.rectangle([x, y, x + width, y + header_height], fill=(230, 230, 230), outline=(0, 0, 0))
    draw.text((x + 8, y + 3), header, fill=(0, 0, 0), font=FONT_BOLD)
    # Attributes
    text_y = y + header_height + padding
    for line in lines:
        draw.text((x + padding, text_y), line, fill=(0, 0, 0), font=FONT)
        text_y += line_height
    return rect


def connect(draw: ImageDraw.ImageDraw, src_rect: list[int], dst_rect: list[int], label: str):
    # Connect center of right side of src to center of left side of dst if dst is to the right, else connect bottoms
    sx1, sy1, sx2, sy2 = src_rect
    dx1, dy1, dx2, dy2 = dst_rect
    src_center = ((sx1 + sx2) // 2, (sy1 + sy2) // 2)
    dst_center = ((dx1 + dx2) // 2, (dy1 + dy2) // 2)
    # Simple straight line
    draw.line([src_center, dst_center], fill=(0, 0, 0), width=2)
    # Label near the middle
    mid_x = (src_center[0] + dst_center[0]) // 2
    mid_y = (src_center[1] + dst_center[1]) // 2
    draw.text((mid_x + 6, mid_y - 6), label, fill=(0, 0, 0), font=FONT)


if __name__ == "__main__":
    # Canvas
    width, height = 1400, 900
    img = Image.new("RGB", (width, height), color=(250, 250, 250))
    draw = ImageDraw.Draw(img)

    try:
        # Try to use a nicer font if available
        FONT = ImageFont.truetype("DejaVuSans.ttf", 14)
        FONT_BOLD = ImageFont.truetype("DejaVuSans-Bold.ttf", 16)
    except Exception:
        FONT = ImageFont.load_default()
        FONT_BOLD = ImageFont.load_default()

    # Title
    draw.text((20, 20), "Snowflake Schema (2 dims; Time as single attribute) — LOAN Fact", fill=(0, 0, 0), font=FONT_BOLD)

    # Dimension: CUSTOMER
    customer_lines = [
        "[PK] customer_sk",
        "[CK] account_number",
        "[CK] customer_id",
        "full_name",
        "address",
    ]
    customer_rect = draw_text_block(draw, (80, 140), 420, "DIM CUSTOMER", customer_lines)

    # Dimension: INSURANCE_COMPANY
    company_lines = [
        "[PK] insurance_company_sk",
        "[CK] company_id",
        "name",
        "address",
    ]
    company_rect = draw_text_block(draw, (880, 140), 420, "DIM INSURANCE_COMPANY", company_lines)

    # Fact: LOAN (Time dimension collapsed to attributes)
    fact_lines = [
        "[PK] loan_id",
        "[FK] customer_sk → DIM CUSTOMER",
        "[FK] insurance_company_sk → DIM INSURANCE_COMPANY",
        "loan_type",
        "amount",
        "interest_rate",
        "insurance_rate",
        "currency",
        "when_granted_date (DATE)",
        "when_repaid_date (DATE)",
    ]
    fact_rect = draw_text_block(draw, (380, 480), 600, "FACT LOAN", fact_lines)

    # Connectors
    connect(draw, fact_rect, customer_rect, "n:1 (FK)")
    connect(draw, fact_rect, company_rect, "n:1 (FK)")

    # Legend
    legend_lines = [
        "[PK] Primary Key (surrogate)",
        "[CK] Candidate/Natural Key",
        "[FK] Foreign Key",
        "Time dimension reduced: stored as DATE attributes in FACT",
    ]
    draw_text_block(draw, (80, 760), 820, "Legend", legend_lines)

    # Export BMP
    img.save("/workspace/solution3.bmp", format="BMP")

