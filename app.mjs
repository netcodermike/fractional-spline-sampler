import { readFileSync } from 'node:fs'
import analyze from './core.js'

try {
  if (process.argv.length !== 3) throw new Error('Usage: node app.mjs input.json')
  const text = new TextDecoder('utf-8', {fatal:true}).decode(readFileSync(process.argv[2]))
  console.log(JSON.stringify(analyze(JSON.parse(text))))
} catch (error) {
  console.error(error.message)
  process.exitCode = 2
}
