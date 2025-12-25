#!/usr/bin/env python3
"""
简化版哨兵测试
"""
import redis
from redis.sentinel import Sentinel
import time

# 配置
sentinel = Sentinel([('192.168.137.141', 26379)], socket_timeout=0.1)
master_name = 'mymaster'
password = 'RedisPass123!'

print("哨兵读取测试")
print("="*40)

# 1. 初始读取
print("1. 初始读取测试...")
master = sentinel.master_for(master_name, password=password, decode_responses=True)
master.set('test_key', 'initial_value')
print(f"   写入: test_key = {master.get('test_key')}")

# 2. 模拟宕机
print("\n2. 请停止主节点 (docker stop redis-master)")
print("   等待20秒故障转移...")
time.sleep(20)

# 3. 故障转移后读取
print("\n3. 故障转移后读取...")
try:
    new_master = sentinel.master_for(master_name, password=password, decode_responses=True)
    value = new_master.get('test_key')
    print(f"   ✅ 读取成功: test_key = {value}")
except Exception as e:
    print(f"   ❌ 读取失败: {e}")