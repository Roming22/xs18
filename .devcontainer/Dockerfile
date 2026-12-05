FROM quay.io/fedora/fedora:latest

RUN dnf install -y \
        awk \
        curl \
        gcc-g++ \
        git \
        libjpeg-turbo-devel \
        npm \
        openssl-devel \
        python3-devel \
        xz-devel \
        zlib-ng-compat-devel \
    && curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \
        | sh -s -- -y --default-toolchain stable \
    && . "$HOME/.cargo/env" \
    && rustup target add thumbv6m-none-eabi \
    && rustup component add llvm-tools \
    && cargo install flip-link cargo-binutils cargo-hex-to-uf2 \
    && curl -LsSf https://astral.sh/uv/install.sh | sh \
    && dnf clean all

ENV PATH=/root/.local/bin:/root/.cargo/bin:$PATH:/workspace/bin
