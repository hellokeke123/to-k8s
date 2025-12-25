#!/bin/bash

# 简化版本脚本

echo "启动Docker Compose..."
docker-compose up -d

echo "等待15秒..."
sleep 15
docker-compose down

if [ -f "cp-config.sh" ]; then
    chmod +x cp-config.sh
    ./cp-config.sh
fi

echo "重新启动Docker Compose..."
docker-compose up -d

echo "部署完成！"
docker-compose ps