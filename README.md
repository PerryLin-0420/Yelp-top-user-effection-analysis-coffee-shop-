# CoffeeKing Top User 影響力分析

## 專案簡介
本專案旨在分析 CoffeeKing 平台上 Top User 對其朋友及社群的影響力，並找出最佳 Top User 百分比（Sweet Spot / 分水嶺），以量化用戶影響力並提供直覺化呈現。分析結果可作為理解用戶關係網絡、評分影響及社群動態的重要參考。

---

## 資料說明
- **來源**：CoffeeKing 平台用戶評分與評論資料。
- **範圍**：
  - 選取 Review Count 前十的美國州（AZ、CA、FL、IN、LA、MO、NJ、NV、PA、TN）。
  - Top User 百分比範圍：5%~15%。
- **內容**：
  - Top User 的平均評分 (`top_user_avg_stars`)。
  - Top User 朋友的平均評分 (`friend_avg_stars`)。
  - 咖啡店的平均評分 (`coffee_shop_star`)。
- **資料夾結構**：

---

## 分析流程
1. **Top User 分群與影響力計算**
 - 計算 **Top User Influence Ratio**：Top User 的朋友數量 / Top User 數量。
 - 計算 **Top User Influence People Quantity**：Top User 與朋友數量佔總評論數的比例。
 - 對上述數據進行 **歸一化 (0~1)**，方便比較與可視化。

2. **分水嶺 (Sweet Spot) 判定**
 - 繪製歸一化後的影響力比例與覆蓋人群百分比曲線。
 - 找出曲線交叉區域，確定 Top User 的最佳百分比 (~8.7%)。

3. **統計分析**
 - **單變回歸**：分析 Top User 對朋友平均評分的影響。
   - 計算 Pearson 相關係數。
   - 建立 OLS 回歸模型，評估影響力強度。
 - **多元回歸**：分析 Top User 與朋友評分對咖啡店評分的聯合影響。
   - 使用 robust standard error (HC3) 以考慮異方差。
   - 繪製 3D 回歸平面，展示變數間的聯合效應。

4. **可視化**
 - 單變回歸線：顯示 Top User 對朋友評分的線性關聯。
 - 3D 回歸平面：展示 Top User 與朋友評分對咖啡店評分的聯合影響。
 - 分水嶺圖：展示 Sweet Spot 的位置。


## 主要結果
- **最佳 Top User 百分比**：約 8.7%。
- **Top User 對朋友評分影響**：
- Pearson r ≈ 0.884，p < 0.001
- 單變回歸 R² ≈ 0.781
- **Top User 與朋友評分對咖啡店評分影響**：
- 多元回歸 R² ≈ 0.636
- Top User coef ≈ 0.363，Friend coef ≈ 0.515，皆 p < 0.001
- 分水嶺能有效找出影響力最顯著的 Top User 百分比。
- Tableau:"https://public.tableau.com/shared/GWW2M37KZ?:display_count=n&:origin=viz_share_link"
---

## 使用方法
1. **資料準備**
 - 將 CSV 檔放入 `CSV/` 資料夾。
2. **分析程式**
 - 執行 `top user and friend avg star.py`，程式將：
   - 計算 Top User 影響力。
 - 執行 `star correlation analysis.py`，程式將：
   - 繪製影響力圖、回歸圖及 3D 平面圖。
   - 輸出歸一化後的分析結果 CSV。
3. **可視化**
 - 圖表將自動生成，可用於報告或簡報。

---

## 專案意義
- 提供量化的 Top User 影響力衡量方法。
- 區分高影響力用戶與一般用戶，協助平台策略決策。
- 可作為數據分析或資料科學面試作品，展現完整的分析流程與結論。
- 分析方法與程式碼可擴展至其他州或不同用戶群。

---

## 未來方向
- 擴展至更多州或全美用戶。
- 引入更多變數（如評論長度、互動頻率等）建立更高階模型。
- 探索非線性影響模型或網絡分析方法，以提升分析深度。
