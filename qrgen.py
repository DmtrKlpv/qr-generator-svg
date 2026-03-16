import qrcode
import qrcode.image.svg
import qrcode
import qrcode.image.svg
import sys
import os


def generate_qr(link, filename):
    # Ссылка, которую нужно зашифровать
    # link = input("link: ")
    # Проверяем расширение
    if not filename.lower().endswith('.svg'):
        filename += '.svg'

    factory = qrcode.image.svg.SvgPathImage
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
        image_factory=factory
    )

    qr.add_data(link)
    qr.make(fit=True)
    img = qr.make_image()

    try:
        with open(filename, "wb") as f:
            img.save(f)
        print(f"Готово! QR-код сохранен в файл: {filename}")
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")


if __name__ == "__main__":
    # Если аргументы переданы через консоль: generator.exe <ссылка> <имя_файла>
    if len(sys.argv) > 2:
        user_link = sys.argv[1]
        user_file = sys.argv[2]
    else:
        # Интерактивный ввод
        user_link = input("Введите ссылку: ")
        user_file = input("Введите название файла (например, my_code): ")

    generate_qr(user_link, user_file)