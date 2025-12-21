from PIL import Image

class ImageHandler:
    def __init__(self, path):
        self.path = path
        self.image = None

    def load_image(self):
        """Загружает изображение из файла."""
        print(f"Загрузка изображения: {self.path}")
        try:
            self.image = Image.open(self.path)
            print("Изображение успешно загружено!")
            return self.image
        except Exception as e:
            print(f"Ошибка при загрузке: {e}")
            raise

    def rotate_90(self):
        """Поворачивает изображение на 90 градусов."""
        if self.image is None:
            print(" Изображение не загружено!")
            return None
        print("Поворот изображения на 90 градусов...")
        self.image = self.image.rotate(90, expand=True)
        print("Поворот выполнен.")
        return self.image

    def crop_to_150(self):
        """Обрезает изображение до 150x150 пикселей."""
        if self.image is None:
            print("Изображение не загружено!")
            return None
        width, height = self.image.size
        print(f"Исходный размер: {width}x{height}")
        left = 0
        top = 0
        right = min(width, 150)
        bottom = min(height, 150)
        print(f"Обрезка до: {right}x{bottom}")
        self.image = self.image.crop((left, top, right, bottom))
        print("Обрезка выполнена.")
        return self.image

    def save(self, save_path):
        """Сохраняет изображение в указанный файл."""
        if self.image is None:
            print("Нечего сохранять — изображение не загружено!")
            return False
        try:
            self.image.save(save_path)
            print(f"Изображение сохранено: {save_path}")
            return True
        except Exception as e:
            print(f"Ошибка при сохранении: {e}")
            return False