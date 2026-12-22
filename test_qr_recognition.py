import json
import tempfile
import unittest
from pathlib import Path

import cv2
import numpy as np
import qrcode

from qr_codes import CARD_VALUES, recognize_card, recognize_image


def make_qr_image(payload: str) -> np.ndarray:
	image = qrcode.make(payload).convert("RGB")
	return cv2.cvtColor(np.asarray(image), cv2.COLOR_RGB2BGR)


def make_card_payload(value: str) -> str:
	return json.dumps(
		{"type": "misty-planning-poker", "version": 1, "value": value},
		separators=(",", ":"),
	)


class QRRecognitionTests(unittest.TestCase):
	def test_recognizes_every_card_value_from_an_image(self) -> None:
		for value in CARD_VALUES:
			with self.subTest(value=value):
				self.assertEqual(recognize_image(make_qr_image(make_card_payload(value))), value)

	def test_recognizes_card_from_an_image_file(self) -> None:
		image = make_qr_image(make_card_payload("13"))
		with tempfile.TemporaryDirectory() as directory:
			image_path = Path(directory) / "card.png"
			self.assertTrue(cv2.imwrite(str(image_path), image))
			self.assertEqual(recognize_card(image_path), "13")

	def test_rejects_an_image_without_a_qr_code(self) -> None:
		with self.assertRaisesRegex(ValueError, "No QR code detected"):
			recognize_image(np.zeros((100, 100, 3), dtype=np.uint8))

	def test_rejects_non_object_payload(self) -> None:
		with self.assertRaisesRegex(ValueError, "JSON object"):
			recognize_image(make_qr_image("[]"))

	def test_rejects_wrong_card_type(self) -> None:
		payload = json.dumps({"type": "other", "version": 1, "value": "13"})
		with self.assertRaisesRegex(ValueError, "not a Misty Planning Poker card"):
			recognize_image(make_qr_image(payload))

	def test_rejects_unsupported_payload_version(self) -> None:
		payload = json.dumps(
			{"type": "misty-planning-poker", "version": 2, "value": "13"}
		)
		with self.assertRaisesRegex(ValueError, "unsupported payload version"):
			recognize_image(make_qr_image(payload))

	def test_rejects_unsupported_card_value(self) -> None:
		payload = make_card_payload("999")
		with self.assertRaisesRegex(ValueError, "unsupported card value"):
			recognize_image(make_qr_image(payload))


if __name__ == "__main__":
	unittest.main()
