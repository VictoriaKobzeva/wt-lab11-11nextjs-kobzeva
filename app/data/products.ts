export type Product = {
  id: number;
  name: string;
  category: string;
  price: number;
  description: string;
  isAvailable: boolean;
};

export const products: Product[] = [
  {
    id: 1,
    name: "Ноутбук Lenovo IdeaPad",
    category: "Электроника",
    price: 2499,
    description: "16 ГБ ОЗУ, SSD 512 ГБ, экран 15,6″. Подходит для учёбы и работы.",
    isAvailable: true,
  },
  {
    id: 2,
    name: "Мышь Logitech M185",
    category: "Аксессуары",
    price: 49.9,
    description: "Беспроводная мышь с USB-приёмником, до 12 месяцев работы.",
    isAvailable: true,
  },
  {
    id: 3,
    name: "Клавиатура A4Tech",
    category: "Аксессуары",
    price: 129,
    description: "Мембранная клавиатура с русской раскладкой и защитой от влаги.",
    isAvailable: false,
  },
  {
    id: 4,
    name: "Монитор Dell 24″",
    category: "Электроника",
    price: 899,
    description: "IPS-матрица, Full HD, HDMI и DisplayPort, регулировка высоты.",
    isAvailable: true,
  },
  {
    id: 5,
    name: "Наушники Sony WH-CH520",
    category: "Аудио",
    price: 349,
    description: "Беспроводные наушники с микрофоном, до 50 часов автономной работы.",
    isAvailable: true,
  },
  {
    id: 6,
    name: "Веб-камера Logitech C270",
    category: "Аксессуары",
    price: 189,
    description: "HD 720p, встроенный микрофон, крепление на монитор.",
    isAvailable: false,
  },
];
