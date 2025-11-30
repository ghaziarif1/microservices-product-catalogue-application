ARG BASE_IMAGE="mcr.microsoft.com/devcontainers/javascript-node:0-20"
FROM ${BASE_IMAGE}

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install --production

# Copy application
COPY . .

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD node -e "require('http').get('http://localhost:8002/health', (r) => {if (r.statusCode !== 200) throw new Error(r.statusCode)})"

# Expose port
EXPOSE 8002

# Start application
CMD ["npm", "start"]
