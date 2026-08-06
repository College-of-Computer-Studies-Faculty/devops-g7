# Start from an image that already has Node installed.
FROM node:22-alpine

# Every command after this runs inside /app in the image.
WORKDIR /app

# TODO 1: copy package.json and package-lock.json into the image.
COPY package.json package-lock.json ./

# TODO 2: install the dependencies.
RUN npm ci

# Now copy the rest of the source.
COPY . .

# TODO 3: build the application for production.
RUN npm run build

# Document that this app listens on port 3000.
EXPOSE 3000

# TODO 4: the command that starts the app when the container runs.
CMD ["node", ".output/server/index.mjs"]
