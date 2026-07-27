FROM node:18-alpine

WORKDIR /app

# Копировать package.json
COPY package.json package-lock.json ./

# Установить зависимости
RUN npm ci

# Копировать код
COPY . .

# Expose порт
EXPOSE 3000

# Команда по умолчанию
CMD ["npm", "run", "dev"]