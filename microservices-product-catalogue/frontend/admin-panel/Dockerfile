ARG BASE_IMAGE="mcr.microsoft.com/devcontainers/javascript-node:0-20"
FROM ${BASE_IMAGE} AS builder

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

ARG BASE_IMAGE
FROM ${BASE_IMAGE}

WORKDIR /app

RUN npm install -g http-server

COPY --from=builder /app/dist/admin-panel ./dist

EXPOSE 4200

HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD node -e "require('http').get('http://localhost:4200/', (r) => {if (r.statusCode !== 200) throw new Error(r.statusCode)})"

CMD ["http-server", "dist", "-p", "4200", "--gzip", "-c-1"]
