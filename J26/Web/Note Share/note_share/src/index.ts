import express from 'express';
import crypto from 'crypto';
import { DatabaseSync } from 'node:sqlite';
import db from './database';
import cookieSession from 'cookie-session';
import DOMPurify from 'isomorphic-dompurify';
import hashcash from '@mawoka/hashcash';

function isString(value: unknown): value is string {
	return !!value && typeof value === 'string';
}

declare global {
	namespace Express {
		interface Request {
			db: DatabaseSync;
			session: {
				pow: string;
			};
		}
	}
}

const app = express();

app.use(express.urlencoded());
app.set('view engine', 'ejs');
app.use(
	cookieSession({
		secret: 'REDACTED'
	})
);

app.use((req, res, next) => {
	req.db = db;

	db.exec(`CREATE TABLE IF NOT EXISTS notes (
		id VARCHAR(36) NOT NULL PRIMARY KEY,
		content TEXT NOT NULL
	);`);

	if (!('pow' in req.session) || !req.session.pow) {
		req.session.pow = crypto.randomBytes(4).toString('hex');
	}

	next();
});

app.get('/', (req, res) => {
	res.render('index');
});

app.post('/note', (req, res) => {
	const content = req.body.content;
	if (!isString(content)) {
		res.status(400).send('Invalid content');
		return;
	}

	const id = crypto.randomUUID();
	const sanitized = DOMPurify.sanitize(content);

	const query = req.db.prepare('INSERT INTO notes (id, content) VALUES (?, ?)');
	query.run(id, sanitized);

	res.redirect('/?id=' + id);
});

app.get('/report', (req, res) => {
	res.render('report', {
		pow: req.session.pow,
		flash: false,
		error: null,
		note: ''
	});
});

app.post('/report', async (req, res) => {
	const note = req.body.note;
	if (!isString(note)) {
		res.render('report', {
			pow: req.session.pow,
			flash: false,
			error: 'Invalid note id',
			note: note
		});
		return;
	}
	const pow = req.body.pow;
	if (!isString(pow)) {
		res.render('report', {
			pow: req.session.pow,
			flash: false,
			error: 'Invalid pow',
			note: note
		});
		return;
	}
	if (!hashcash.check(pow.trim(), req.session.pow, 26)) {
		res.render('report', {
			pow: req.session.pow,
			flash: false,
			error: 'Invalid pow',
			note: note
		});
		return;
	}
	req.session.pow = crypto.randomBytes(4).toString('hex');

	await fetch(`http://${process.env.HEADLESS_HOST}`, {
		method: 'POST',
		headers: {
			'Content-Type': 'application/json',
			'X-Auth': process.env.HEADLESS_AUTH!
		},
		body: JSON.stringify({
			actions: [
				{
					type: 'request',
					url: `${process.env.DOMAIN}`
				},
				{
					type: 'set-cookie',
					name: 'flag',
					value: process.env.FLAG || 'CCIT{REDACTED}'
				},
				{
					type: 'request',
					url: `${process.env.DOMAIN}/?id=${note}`,
					timeout: 5
				},
				{ type: 'sleep', time: 5 }
			]
		})
	});

	res.render('report', {
		pow: req.session.pow,
		flash: true,
		error: null,
		note: ''
	});
});

app.get('/:id', (req, res) => {
	const query = req.db.prepare('SELECT * FROM notes WHERE id = ?');
	const note = query.get(req.params.id);
	if (!note) {
		res.status(404).send('404 not found');
		return;
	}
	res.json({
		content: note.content
	});
});

app.listen(3000, '0.0.0.0', () => {
	console.log('Server is running on http://localhost:3000');
});
