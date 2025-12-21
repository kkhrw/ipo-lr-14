from classes.image_handler import ImageHandler
from classes.image_processor import ImageProcessor

def main():
    print("=" * 50)


    input_path = input("Введите путь к исходному изображению (например, cat.jpg): ").strip()
    output_filename = input("Введите имя выходного файла (например, result.png): ").strip()

    handler = ImageHandler(input_path)

    try:

        image = handler.load_image()
        print(f" Исходный режим: {image.mode}, Размер: {image.size}")

        image = handler.rotate_90()
        print(f" После поворота: {image.mode}, Размер: {image.size}")

        image = handler.crop_to_150()
        print(f" После обрезки: {image.mode}, Размер: {image.size}")

        processor = ImageProcessor(image)

        image = processor.convert_to_bw()
        print(f" После ЧБ: {image.mode}")

        image = processor.add_text("Вариант 2")
        print(f"После добавления текста: {image.mode}, Размер: {image.size}")


        handler.image = image

   
        success = handler.save(output_filename)
        if success:
            print(f"\nГотово! Изображение сохранено: {output_filename}")
        else:
            print("\n Не удалось сохранить изображение.")

    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")
        print("Проверьте путь к файлу и убедитесь, что он является изображением.")

if __name__ == "__main__":
    main()  