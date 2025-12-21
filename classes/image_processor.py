from PIL import ImageDraw, ImageFont

class ImageProcessor:
    def __init__(self, image):
        self.image = image

    def convert_to_bw(self):
        "Применяет чёрно-белый фильтр."
        if self.image is None:
            print("Изображение не передано!")
            return None
        print("Применение чёрно-белого фильтра...")
        self.image = self.image.convert("L")
        print(f"Режим изображения: {self.image.mode}") 
        return self.image

    def add_text(self, text="Вариант 2"):
        "Добавляет текст в верхний левый угол."
        if self.image is None:
            print(" Изображение не передано!")
            return None
        print(f" Добавление текста: '{text}' в верхний левый угол...")
        draw = ImageDraw.Draw(self.image)
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except Exception as e:
            print(f"Не удалось загрузить arial.ttf: {e}")
            print("Используем стандартный шрифт.")
            font = ImageFont.load_default()
        draw.text((10, 10), text, font=font, fill="white")
        print("Текст успешно добавлен.")

        return self.image