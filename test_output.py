"""Regression tests for the sticker output format and transparency."""

import os
import tempfile
import unittest

from click.testing import CliRunner
from PIL import Image

from hexsticker import create_hexsticker
from hexsticker.cli import hexsticker
from hexsticker.create import TRANSPARENT_FILE_TYPES
from hexsticker.exception import InvalidOption


class OutputTest(unittest.TestCase):
    def setUp(self):
        self.runner = CliRunner()
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.directory = directory.name
        self.photo = os.path.join(self.directory, 'my.photo.jpg')
        self.logo = os.path.join(self.directory, 'logo.png')
        Image.new('RGB', (120, 120), 'blue').save(self.photo)
        Image.new('RGBA', (120, 120), (255, 0, 0, 128)).save(self.logo)

    def test_jpg_default_output(self):
        result = self.runner.invoke(hexsticker, [self.photo])
        self.assertEqual(result.exit_code, 0, result.output)
        with Image.open(os.path.join(self.directory, 'my.photo-sticker.jpg')) as sticker:
            self.assertEqual(sticker.format, 'JPEG')
            self.assertEqual(sticker.mode, 'RGB')
            self.assertTrue(all(channel > 245 for channel in sticker.getpixel((0, 0))))
            self.assertGreater(sticker.getpixel((50, 60))[2], 245)

    def test_jpeg_composites_source_alpha_over_background(self):
        output = create_hexsticker(self.logo, os.path.join(self.directory, 'sticker.JPEG'), background_color='blue',
                                   supersample=2, padding_size=3, border_size=4)
        with Image.open(output) as sticker:
            self.assertEqual(sticker.format, 'JPEG')
            self.assertGreater(sticker.getpixel((0, 0))[2], 245)
            for value, expected in zip(sticker.getpixel((50, 60)), (128, 0, 127)):
                self.assertAlmostEqual(value, expected, delta=5)

    def test_transparent_outputs_from_jpeg(self):
        for extension in sorted(TRANSPARENT_FILE_TYPES):
            with self.subTest(extension=extension):
                output = os.path.join(self.directory, 'sticker.' + extension)
                result = self.runner.invoke(hexsticker, [self.photo, '-o', output])
                self.assertEqual(result.exit_code, 0, result.output)
                with Image.open(output) as sticker:
                    rgba = sticker.convert('RGBA')
                    self.assertEqual(rgba.getpixel((0, 0))[3], 0)
                    self.assertEqual(rgba.getpixel((50, 60))[3], 255)

    def test_other_opaque_formats(self):
        for extension in ('bmp', 'eps'):
            with self.subTest(extension=extension):
                output = create_hexsticker(self.logo, os.path.join(self.directory, 'sticker.' + extension))
                with Image.open(output) as sticker:
                    self.assertEqual(sticker.mode, 'RGB')
                    if extension == 'bmp':
                        self.assertEqual(sticker.getpixel((0, 0)), (255, 255, 255))
                        self.assertEqual(sticker.getpixel((50, 60)), (255, 127, 127))

    def test_opaque_png(self):
        result = self.runner.invoke(hexsticker, [self.logo, '--opaque', '--background-color', 'blue'])
        self.assertEqual(result.exit_code, 0, result.output)
        with Image.open(os.path.join(self.directory, 'logo-sticker.png')) as sticker:
            self.assertEqual(sticker.mode, 'RGB')
            self.assertEqual(sticker.getpixel((0, 0)), (0, 0, 255))
            self.assertEqual(sticker.getpixel((50, 60)), (128, 0, 127))

    def test_invalid_transparency_is_reported_before_writing(self):
        result = self.runner.invoke(hexsticker, [self.photo, '--transparent'])
        self.assertNotEqual(result.exit_code, 0)
        self.assertIn('JPEG', result.output)
        self.assertIn('transparency', result.output)
        help_text = self.runner.invoke(hexsticker, ['--help']).output
        for extension in TRANSPARENT_FILE_TYPES:
            self.assertIn(extension.upper(), result.output)
            self.assertIn(extension.upper(), help_text)
        self.assertFalse(os.path.exists(os.path.join(self.directory, 'my.photo-sticker.jpg')))
        with self.assertRaises(InvalidOption):
            create_hexsticker(self.logo, os.path.join(self.directory, 'sticker.jpg'), background_color='#12345680')
        with self.assertRaises(InvalidOption):
            create_hexsticker(self.logo, os.path.join(self.directory, 'sticker.png'),
                              transparent=False, background_color='#12345600')
