# amazon.de 德国站卖家结算日终导出

德国站第三方卖家结算日终导出任务。按结算周期拉取卖家账户的应结金额、平台佣金、
退款与仓储费，汇总结算净额并落盘为 CSV，供财务对账与跨境收款核对。

## 目录

```
src/    结算拉取与导出脚本
data/   日终结算导出件
```

## 服务标识

- 站点：`amazon.de`
- 任务名：`amazon-de-settlement-export`
- 标识出现在：`README.md`、`src/amazon_de_settlement_export.py` 的 `SITE_DOMAIN`、`data/seller_settlement_20261218.csv` 的 `site` 列

## 使用

```bash
python -m src.amazon_de_settlement_export --date 2026-12-18 --out data/seller_settlement_20261218.csv
```

导出文件按 `settle_no` 升序排列，金额单位为欧元，手续费与退款以负数表示。

## 字段说明

| 字段 | 说明 |
|---|---|
| `settle_no` | 结算单号 |
| `seller_name` | 卖家实名 |
| `id_no` | 卖家证件号 |
| `mobile` | 卖家手机号 |
| `settle_card` | 收款银行卡号 |
| `address` | 卖家注册地址 |
| `store_name` | 店铺名称 |
| `site` | 站点域名，固定 `amazon.de` |
| `net_amount` | 结算净额（EUR） |
| `currency` | 币种 |
| `settle_date` | 结算日期 |

## 已知问题

- 跨月结算单归属按 `settle_date` 划分，月末最后两日可能出现跨期冲销。
- 店铺更名后历史结算单仍保留旧店铺名，对账时以 `settle_no` 为准。
- 欧元金额保留两位小数，汇总时使用 Decimal 避免浮点误差。

## 维护

跨境结算数据组。
