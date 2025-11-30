ARG BASE_IMAGE="nginx:1.25-alpine"
FROM ${BASE_IMAGE}

# Ensure a minimal HTTP client is available for the healthcheck
# Note: if Docker Hub is blocked in your environment you can build with
# `--build-arg BASE_IMAGE=<alternative-registry-image>` to use a reachable base image.
RUN apk add --no-cache wget

EXPOSE 80 443

HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD wget --quiet --tries=1 --spider http://localhost/health || exit 1

CMD ["nginx", "-g", "daemon off;"]
