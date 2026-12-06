const fs = require('node:fs/promises')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
const {chromium} = require('playwright')
async function render() {
  const profile = await fs.mkdtemp(path.join(__dirname,'print-profile-'))
  const ctx = await chromium.launchPersistentContext(profile,{headless:true,executablePath:process.env.CHROME_PATH || undefined,args:['--disable-gpu','--disable-background-networking','--no-first-run']})
  try {
    for(const name of ['front','part-iv']) {
      const page=await ctx.newPage()
      await page.goto(pathToFileURL(path.join(__dirname,name+'.html')).href)
      await page.evaluate(()=>document.fonts.ready)
      const pdf=await page.pdf({preferCSSPageSize:true,printBackground:true,tagged:true,outline:true})
      await fs.writeFile(path.join(__dirname,name+'.pdf'),pdf,{flag:'wx'})
      await page.close()
      console.log(name, pdf.length)
    }
  } finally {await ctx.close()}
}
render().catch(e=>{console.error(e);process.exitCode=1})
