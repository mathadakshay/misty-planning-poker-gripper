import argparse
import json
from pathlib import Path

import cv2
import numpy as np
import qrcode
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


# A commonly used Planning Poker sequence, including one undecided card.
CARD_VALUES = ("0", "1/2", "1", "2", "3", "5", "8", "13", "20", "40", "100", "?")
DEFAULT_OUTPUT = Path(__file__).resolve().with_name("planning_poker_cards.pdf")

CARD_WIDTH = 59 * mm
CARD_HEIGHT = 91 * mm
CARD_GAP = 4 * mm
QR_SIZE = 40 * mm
GRID_COLUMNS = 3
GRID_ROWS = 4


def create_cards_pdf(output_path: Path) -> None:
	"""Create a printable A4 PDF with one unique QR code on each card."""
	page_width, page_height = A4
	grid_width = GRID_COLUMNS * CARD_WIDTH + (GRID_COLUMNS - 1) * CARD_GAP
	grid_height = GRID_ROWS * CARD_HEIGHT + (GRID_ROWS - 1) * CARD_GAP
	left_margin = (page_width - grid_width) / 2
	top_margin = (page_height - grid_height) / 2

	pdf = canvas.Canvas(str(output_path), pagesize=A4)
	pdf.setTitle("Misty Planning Poker Cards")

	for index, value in enumerate(CARD_VALUES):
		column = index % GRID_COLUMNS
		row = index // GRID_COLUMNS
		x = left_margin + column * (CARD_WIDTH + CARD_GAP)
		y = page_height - top_margin - (row + 1) * CARD_HEIGHT - row * CARD_GAP

		# Structured payload lets the later recognition module extract the value.
		payload = json.dumps(
			{"type": "misty-planning-poker", "version": 1, "value": value},
			separators=(",", ":"),
		)
		qr = qrcode.QRCode(
			error_correction=qrcode.constants.ERROR_CORRECT_H,
			box_size=10,
			border=4,
		)
		qr.add_data(payload)
		qr.make(fit=True)
		qr_image = qr.make_image(fill_color="black", back_color="white").convert("RGB")

		pdf.setLineWidth(0.6)
		pdf.rect(x, y, CARD_WIDTH, CARD_HEIGHT)
		pdf.setFont("Helvetica-Bold", 20 if len(value) < 3 else 16)
		pdf.drawCentredString(x + CARD_WIDTH / 2, y + CARD_HEIGHT - 9 * mm, value)
		pdf.drawImage(
			ImageReader(qr_image),
			x + (CARD_WIDTH - QR_SIZE) / 2,
			y + 7 * mm,
			width=QR_SIZE,
			height=QR_SIZE,
		)

	pdf.save()
	print(f"Created {len(CARD_VALUES)} cards: {output_path}")


def recognize_image(image: np.ndarray) -> str:
	"""Decode a Planning Poker QR code from an OpenCV image and return its value."""
	if image.size == 0:
		raise ValueError("Input image is empty")

	detector = cv2.QRCodeDetector()
	decoded_text, _, _ = detector.detectAndDecode(image)
	if not decoded_text:
		raise ValueError("No QR code detected in the image")

	try:
		payload = json.loads(decoded_text)
	except json.JSONDecodeError as error:
		raise ValueError("QR code does not contain valid JSON") from error

	if not isinstance(payload, dict):
		raise ValueError("QR code payload must be a JSON object")
	if payload.get("type") != "misty-planning-poker":
		raise ValueError("QR code is not a Misty Planning Poker card")
	if payload.get("version") != 1:
		raise ValueError("QR code uses an unsupported payload version")

	value = payload.get("value")
	if not isinstance(value, str) or value not in CARD_VALUES:
		raise ValueError("QR code contains an unsupported card value")

	return value


def recognize_card(image_path: Path) -> str:
	"""Read a Planning Poker QR code from an image file and return its value."""
	image = cv2.imread(str(image_path))
	if image is None:
		raise ValueError(f"Could not read image: {image_path}")

	try:
		return recognize_image(image)
	except ValueError as error:
		raise ValueError(f"{error}: {image_path}") from error


def main() -> None:
	parser = argparse.ArgumentParser(
		description="Generate or recognize Misty Planning Poker QR cards."
	)
	parser.add_argument(
		"--output",
		type=Path,
		default=DEFAULT_OUTPUT,
		help="PDF output path (default: planning_poker_cards.pdf beside this script)",
	)
	parser.add_argument(
		"--recognize",
		nargs="+",
		metavar="IMAGE",
		help="decode one or more card images instead of generating the PDF",
	)
	args = parser.parse_args()

	if args.recognize:
		failed = False
		for image_path in args.recognize:
			try:
				value = recognize_card(Path(image_path))
				print(f"{image_path}: card value {value}")
			except ValueError as error:
				print(f"{error}")
				failed = True
		if failed:
			raise SystemExit(1)
	else:
		create_cards_pdf(args.output)


if __name__ == "__main__":
	main()
