const express = require('express');
const app = express();
app.use(express.json());


app.get('/', (req, res) => {
    const n = req.query.n;
    if (n == 9999999999999999 ){
        return res.json({ flag: "CCIT{REDACTED}" });
    }
    res.json({ ok: false });
});


app.listen(3000, () => {
  console.log('Server is running on port 3000');
});