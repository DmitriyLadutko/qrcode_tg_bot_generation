from io import BytesIO
import qrcode
from qrcode.image.svg import SvgImage

QR_ERROR_MAP = {
    "L": qrcode.constants.ERROR_CORRECT_L,
    "M": qrcode.constants.ERROR_CORRECT_M,
    "Q": qrcode.constants.ERROR_CORRECT_Q,
    "H": qrcode.constants.ERROR_CORRECT_H,
}


def generate_qr_bytes(
        data: str,
        box_size: int = 10,
        border: int = 4,
        error: str = "M",
        fill_color: str = "black",
        back_color: str = "white",
        fmt: str = "PNG",
) -> BytesIO:
    """
    Возвращает BytesIO с изображением QR в указанном формате (PNG или SVG).
    """
    fmt = fmt.upper()
    if fmt == "SVG":
        qr = qrcode.QRCode(
            error_correction=QR_ERROR_MAP.get(error, qrcode.constants.ERROR_CORRECT_M),
            box_size=box_size,
            border=border,
            image_factory=SvgImage,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image()
        bio = BytesIO()
        # SvgImage.save expects a file-like
        img.save(bio)
        bio.seek(0)
        return bio

    # PNG (PIL)
    qr = qrcode.QRCode(
        error_correction=QR_ERROR_MAP.get(error, qrcode.constants.ERROR_CORRECT_M),
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")
    bio = BytesIO()
    img.save(bio, format="PNG")
    bio.seek(0)
    return bio
