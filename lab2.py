import os
import datetime
import cv2

BASE_DIR = r"C:\Lab2_Media"
INPUT_DIR = os.path.join(BASE_DIR, "data", "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "output")
LOG_FILE = os.path.join(BASE_DIR, "logs", "history.txt")

def process_image(image_path):
    img = cv2.imread(image_path)
    
    if img is None:
        raise ValueError("Не удалось прочитать файл как изображение.")

    gaussian_blur = cv2.GaussianBlur(img, (9, 9), 0)
    unsharp_img = cv2.addWeighted(img, 11, gaussian_blur, -10, 0)

    yuv_img = cv2.cvtColor(unsharp_img, cv2.COLOR_BGR2YUV)
    yuv_img[:, :, 0] = cv2.equalizeHist(yuv_img[:, :, 0])
    final_result = cv2.cvtColor(yuv_img, cv2.COLOR_YUV2BGR)

    return final_result

def main():
    print(f"Программа ищет файлы в папке: {BASE_DIR}")
    
    if not os.path.exists(BASE_DIR):
        print(f"Ошибка: Папка {BASE_DIR} не найдена!")
        return

    filename = input("Введите имя файла для обработки (например, image1.jpg или image2.png): ").strip()
    file_path = os.path.join(INPUT_DIR, filename)
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    filter_name = "Повышение резкости (Unsharp Masking) + Выравнивание гистограммы (Equalization)"
    
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError

        if not os.access(file_path, os.W_OK):
            raise PermissionError

        with open(file_path, 'rb') as f:
            pass

        print("Обработка изображения...")
        result_img = process_image(file_path)
        
        os.makedirs(OUTPUT_DIR, exist_ok=True) 
        output_path = os.path.join(OUTPUT_DIR, "result.jpg")
        
        cv2.imwrite(output_path, result_img)
        print(f"Успешно! Результат сохранен в: {output_path}")

        log_message = f"[{now}] Файл: {filename} | Фильтр: {filter_name} | Статус: Успешно\n"
        with open(LOG_FILE, 'a', encoding='UTF-8') as log:
            log.write(log_message)

    except PermissionError:
        error_msg = f"Ошибка: Нет прав на чтение файла {filename}. Обратитесь к администратору"
        print(error_msg)
        log_message = f"[{now}] Файл: {filename} | Фильтр: {filter_name} | Статус: Ошибка доступа\n"
        with open(LOG_FILE, 'a', encoding='UTF-8') as log:
            log.write(log_message)

    except FileNotFoundError:
        print("Ошибка: Файл не найден")
        log_message = f"[{now}] Файл: {filename} | Фильтр: {filter_name} | Статус: Файл не найден\n"
        with open(LOG_FILE, 'a', encoding='UTF-8') as log:
            log.write(log_message)

    except IOError:
        print(f"Ошибка: Проблема с доступом к файлу {filename}. Обратитесь к администратору")
        log_message = f"[{now}] Файл: {filename} | Фильтр: {filter_name} | Статус: Ошибка доступа (IOError)\n"
        with open(LOG_FILE, 'a', encoding='UTF-8') as log:
            log.write(log_message)

    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")

main()