import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from fetch import URL, fetch


VALID_PAYLOAD = b'{ "type": "FeatureCollection", "features": [] }\n'


class SnapshotDownloadTests(unittest.TestCase):
    def test_invalid_response_is_not_cached_and_can_be_retried(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'data' / 'snapshot.geojson'
            responses = [
                Mock(content=b'{"type":"FeatureCollection","features":['),
                Mock(content=b'{"type":"FeatureCollection","features":null}'),
                Mock(content=VALID_PAYLOAD),
            ]
            with patch('fetch.requests.get', side_effect=responses) as get:
                for message in ('valid JSON', 'GeoJSON FeatureCollection'):
                    with self.assertRaisesRegex(ValueError, message):
                        fetch(URL, path)
                    self.assertFalse(path.exists())
                self.assertEqual(fetch(URL, path), path)
                self.assertEqual(path.read_bytes(), VALID_PAYLOAD)
                self.assertEqual(list(path.parent.iterdir()), [path])
                self.assertEqual(fetch(URL, path), path)
                self.assertEqual(get.call_count, 3)

    def test_snapshot_created_during_download_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'snapshot.geojson'

            def complete_other_download(*args, **kwargs):
                path.write_bytes(VALID_PAYLOAD)
                return Mock(content=VALID_PAYLOAD.strip())

            with patch('fetch.requests.get', side_effect=complete_other_download):
                self.assertEqual(fetch(URL, path), path)
            self.assertEqual(path.read_bytes(), VALID_PAYLOAD)
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_failed_publication_leaves_no_partial_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'snapshot.geojson'
            with patch('fetch.requests.get', return_value=Mock(content=VALID_PAYLOAD)):
                with patch.object(Path, 'hardlink_to', side_effect=OSError('write failed')):
                    with self.assertRaisesRegex(OSError, 'write failed'):
                        fetch(URL, path)
            self.assertFalse(path.exists())
            self.assertEqual(list(path.parent.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
