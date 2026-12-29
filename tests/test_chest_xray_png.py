from PIL import Image
import numpy as np
from mlhealth360.processors.chest_xray_png import preprocess_image

def test_preprocess_to_512_grayscale(tmp_path):
    path = tmp_path / "sample.png"
    Image.fromarray(np.arange(100, dtype=np.uint8).reshape(10, 10)).save(path)
    result, metadata = preprocess_image(path)
    assert result.size == (512, 512)
    assert result.mode == "L"
    assert metadata["output_width"] == 512

def test_constant_image_is_handled(tmp_path):
    path = tmp_path / "constant.png"
    Image.fromarray(np.full((20, 30), 128, dtype=np.uint8)).save(path)
    result, _ = preprocess_image(path)
    assert result.size == (512, 512)
    assert result.mode == "L"
