## Regola fondamentale del fallback (CSP3)
direttiva specifica → direttiva generica → default-src<br>
Se `script-src-elem` e `script-src` sono entrambi assenti, ma `default-src` è presente, si applica `default-src` agli elementi `<script>`
***
### Albero di precedenza per gli stili
```text
default-src
└── script-src                  (fallback generico per tutti gli script)
    ├── script-src-elem         (override per <script>...</script>)
    └── script-src-attr         (override per onclick=, onerror=, ...)
```
Le direttive `script-src-elem` e `script-src-attr` sostituiscono `script-src` quando presenti — un browser CSP3-compliant ignora `script-src` se trova la versione più specifica.
***
### Albero di precedenza per gli stili
```text
default-src
└── style-src                   (fallback generico per tutti gli stili)
    ├── style-src-elem          (override per <style>...</style>)
    └── style-src-attr          (override per style="...")
```
***
### Fetch Directives
| Granularità | Direttiva | Controlla |
|---|---|---|
| 🔴 Massima (specifica) | `script-src-elem` | Solo `<script>` tag |
| 🔴 Massima (specifica) | `script-src-attr` | Solo `onclick=`, `onerror=`... |
| 🟡 Media | `script-src` | Tutti gli script (fallback dei due sopra) |
| 🔴 Massima (specifica) | `style-src-elem` | Solo `<style>` tag |
| 🔴 Massima (specifica) | `style-src-attr` | Solo `style="..."` |
| 🟡 Media | `style-src` | Tutti gli stili |
| 🟡 Media | `img-src` | Immagini |
| 🟡 Media | `connect-src` | `fetch`, XHR, WebSocket |
| 🟡 Media | `font-src` | Font |
| 🟡 Media | `media-src` | `<audio>`, `<video>` |
| 🟡 Media | `object-src` | `<object>`, `<embed>` |
| 🟡 Media | `worker-src` | Worker, SharedWorker, ServiceWorker |
| 🟡 Media | `frame-src` | `<iframe>`, `<frame>` |
| 🟢 Minima (fallback) | `default-src` | Tutto ciò che non ha una direttiva specifica |