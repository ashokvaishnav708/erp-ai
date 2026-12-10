FROM node:26-alpine

WORKDIR /app

COPY package*.json pnpm-lock*.yaml pnpm-workspace*.yaml ./

RUN npm install -g pnpm


RUN pnpm install

COPY . .

EXPOSE 5173

CMD ["pnpm", "run", "dev"]

