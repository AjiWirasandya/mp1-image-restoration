import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
from numpy.lib.stride_tricks import sliding_window_view

# ==========================================
# 1. FUNGSI FILTERING CEPAT (VECTORIZED)
# ==========================================

def manual_median_filter(image, kernel_size=3):
    pad = kernel_size // 2
    padded_img = np.pad(image, pad, mode='reflect')
    windows = sliding_window_view(padded_img, (kernel_size, kernel_size))
    return np.median(windows, axis=(2, 3)).clip(0, 255).astype(np.uint8)

def build_gaussian_kernel(size, sigma):
    k = size // 2
    ax = np.arange(-k, k + 1)
    X, Y = np.meshgrid(ax, ax)
    kernel = np.exp(-(X**2 + Y**2) / (2 * sigma**2))
    return kernel / np.sum(kernel)

def manual_gaussian_filter(image, kernel_size=5, sigma=1.5):
    kernel = build_gaussian_kernel(kernel_size, sigma)
    pad = kernel_size // 2
    padded_img = np.pad(image.astype(np.float64), pad, mode='reflect')
    windows = sliding_window_view(padded_img, (kernel_size, kernel_size))
    output = np.tensordot(windows, kernel, axes=([2, 3], [0, 1]))
    return output.clip(0, 255).astype(np.uint8)

# ==========================================
# 2. FUNGSI RESTORASI LANJUTAN
# ==========================================

def manual_unsharp_masking(image, blur_size=9, sigma=2.0, amount=2.0):
    blurred = manual_gaussian_filter(image, kernel_size=blur_size, sigma=sigma).astype(np.float64)
    original = image.astype(np.float64)
    mask = original - blurred
    sharpened = original + (amount * mask)
    return sharpened.clip(0, 255).astype(np.uint8)

def manual_percentile_stretching(image, p_low=2, p_high=98):
    low_val = np.percentile(image, p_low)
    high_val = np.percentile(image, p_high)
    if high_val <= low_val:
        return image
    img_float = image.astype(np.float32)
    stretched = (img_float - low_val) / (high_val - low_val) * 255.0
    return stretched.clip(0, 255).astype(np.uint8)

def apply_per_channel(img_bgr, filter_func, **kwargs):
    b = filter_func(img_bgr[:,:,0], **kwargs)
    g = filter_func(img_bgr[:,:,1], **kwargs)
    r = filter_func(img_bgr[:,:,2], **kwargs)
    return np.stack((b, g, r), axis=-1)

# ==========================================
# 3. PIPELINE UTAMA
# ==========================================

def main():
    if not os.path.exists('output'):
        os.makedirs('output')

    img_path = 'input/lena_noisy.png'
    img_bgr = cv2.imread(img_path)
    
    if img_bgr is None:
        print(f"Error: Gambar tidak ditemukan di {img_path}")
        return

    print("Memulai Pemrosesan...")
    
    print("1. Menerapkan Median Filter")
    step1 = apply_per_channel(img_bgr, manual_median_filter, kernel_size=7)
    step1 = apply_per_channel(step1, manual_median_filter, kernel_size=5)
    
    print("2. Menerapkan Gaussian Blur")
    step2 = apply_per_channel(step1, manual_gaussian_filter, kernel_size=5, sigma=1.5)
    
    print("3. Menerapkan Percentile Histogram Stretching")
    step3 = apply_per_channel(step2, manual_percentile_stretching, p_low=2, p_high=98)
    
    print("4. Menerapkan Unsharp Masking")
    step4 = apply_per_channel(step3, manual_unsharp_masking, blur_size=9, sigma=2.0, amount=2.0)

    # Simpan hasil akhir
    output_path = 'output/lena_restored.png'
    cv2.imwrite(output_path, step4)
    print(f"\nSelesai! Gambar disimpan di {output_path}")

    # Visualisasi
    rgb_noisy = img_bgr[:, :, ::-1]
    rgb_restored = step4[:, :, ::-1]

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(rgb_noisy)
    plt.title("Original Noisy")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(rgb_restored)
    plt.title("Restored")
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    main()