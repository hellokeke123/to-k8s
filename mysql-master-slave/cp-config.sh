#!/bin/bash
# force-switch-all.sh

echo "强制覆盖所有MySQL配置..."
cp -f mysql1/conf/my.cnf.2 mysql1/conf/my.cnf
cp -f mysql2/conf/my.cnf.2 mysql2/conf/my.cnf
cp -f mysql3/conf/my.cnf.2 mysql3/conf/my.cnf
echo "强制覆盖完成"