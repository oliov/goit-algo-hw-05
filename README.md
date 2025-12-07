### Алгоритм Боєра - Мура працює найшвидше в усих випадках (можливо недостатньо оптимізована реалізація інших алгоритмів)


|Text|pattern|algo|time|
|---|---|---|---|
|Text1 |real pattern |kmp|0.04858820200024638|
|Text1 |real pattern |bm |**0.019934799998736707**|
|Text1 |real pattern |rk |0.10719983399758348|
---
|Text|pattern|algo|time|
|---|---|---|---|
|Text2 |real pattern |kmp|0.24290313899837201|
|Text2 |real pattern |bm |**0.08062263399915537**|
|Text2 |real pattern |rk |0.6197047519999614|
---
|Text|pattern|algo|time|
|---|---|---|---|
|Text1 |unreal pattern |kmp|1.8500346909968357|
|Text1 |unreal pattern |bm |**0.28201457300019683**|
|Text1 |unreal pattern |rk |5.863624575002177|
---
|Text|pattern|algo|time|
|---|---|---|---|
|Text2 |unreal pattern |kmp|2.670604787999764|
|Text2 |unreal pattern |bm |**0.3863675200009311**|
|Text2 |unreal pattern |rk |8.528434725998522|
---