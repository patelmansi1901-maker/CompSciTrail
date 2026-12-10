import { Footer, Header } from "../components/common";

const regions = [
  { name: "England", detail: "GCSE · A level · Computing", icon: "✳", color: "mint" },
  { name: "Scotland", detail: "National 5 · Higher · Advanced Higher", icon: "⌘", color: "lilac" },
  { name: "Wales", detail: "GCSE · A level · Digital Technology", icon: "◈", color: "peach" },
  { name: "Northern Ireland", detail: "GCSE · A level · Digital Technology", icon: "⌁", color: "blue" },
];

const topics = [
  { number: "01", name: "Computer systems", detail: "Hardware, software and how computers work.", icon: "▦" },
  { number: "02", name: "Programming", detail: "Build confidence with code and problem solving.", icon: "{ }" },
  { number: "03", name: "Data & representation", detail: "Make sense of binary, data and information.", icon: "◫" },
  { number: "04", name: "Networks & the web", detail: "See how devices connect and communicate.", icon: "⌘" },
];

export function HomePage() {
  return <div className="page-shell">
    <Header>
      <a href="#regions">Choose your region</a>
      <a href="#explore">Explore topics</a>
      <a className="nav-cta" href="#regions">Get started <span aria-hidden="true">↗</span></a>
    </Header>

    <main>
      <section className="hero wrap">
        <div className="hero-copy">
          <div className="eyebrow"><span className="eyebrow-dot" /> YOUR NEXT STEP STARTS HERE</div>
          <h1>Computing makes sense <span>when you find your way.</span></h1>
          <p className="hero-lede">A friendly toolkit for learning computing science. Find the topics you need, follow your curriculum and keep moving forward.</p>
          <div className="hero-actions">
            <a className="button button--primary" href="#regions">Choose your region <span aria-hidden="true">→</span></a>
            <a className="text-link" href="#explore">Browse all topics <span aria-hidden="true">↓</span></a>
          </div>
          <div className="hero-note"><span className="note-spark">✳</span><span>Clear explanations. Useful practice. Progress at your pace.</span></div>
        </div>

        <div className="hero-art" aria-label="Illustration of a learning trail through computing topics" role="img">
          <div className="art-sun" />
          <svg className="trail-line" viewBox="0 0 520 390" fill="none" aria-hidden="true"><path d="M40 340C128 333 78 254 174 248C279 241 203 159 306 160C403 161 343 78 482 48" stroke="#24392e" strokeWidth="3" strokeDasharray="7 10" strokeLinecap="round"/><path d="M40 340C128 333 78 254 174 248C279 241 203 159 306 160C403 161 343 78 482 48" stroke="#f7f5ef" strokeWidth="1" strokeDasharray="7 10" strokeLinecap="round" transform="translate(0 3)"/></svg>
          <div className="art-card card-one"><span className="art-icon art-icon--green">{`{ }`}</span><span><b>Write your first line</b><small>Programming</small></span><span className="check">✓</span></div>
          <div className="art-card card-two"><span className="art-icon art-icon--orange">⌘</span><span><b>How computers think</b><small>Computer systems</small></span></div>
          <div className="art-card card-three"><span className="art-icon art-icon--purple">◫</span><span><b>Make data make sense</b><small>Data & representation</small></span></div>
          <div className="art-pin"><span>YOU ARE<br />HERE</span><i /></div>
          <span className="art-star star-one">✳</span><span className="art-star star-two">✦</span>
          <div className="art-caption">A little progress adds up.</div>
        </div>
        <div className="hero-index"><span>01</span><i /> A TOOLKIT FOR CURIOUS MINDS</div>
      </section>

      <section className="region-section" id="regions">
        <div className="wrap">
          <div className="section-heading">
            <div><div className="eyebrow">START WITH WHAT YOU KNOW</div><h2>Choose your <em>curriculum.</em></h2></div>
            <p>Get content that follows the courses and qualifications in your part of the UK.</p>
          </div>
          <div className="region-grid">{regions.map((region) => <a className="region-card" href="#explore" key={region.name}>
            <span className={`region-icon region-icon--${region.color}`} aria-hidden="true">{region.icon}</span>
            <span className="region-card-copy"><b>{region.name}</b><small>{region.detail}</small></span>
            <span className="region-arrow" aria-hidden="true">↗</span>
          </a>)}</div>
          <p className="region-footnote"><span>✳</span> Not sure yet? You can browse the topics first and choose a curriculum later.</p>
        </div>
      </section>

      <section className="explore-section wrap" id="explore">
        <div className="section-heading explore-heading">
          <div><div className="eyebrow">PICK UP A THREAD</div><h2>Computing, <em>untangled.</em></h2></div>
          <a className="text-link" href="#regions">See all learning paths <span aria-hidden="true">→</span></a>
        </div>
        <div className="topic-grid">{topics.map((topic) => <a className="topic-card" href="#regions" key={topic.number}>
          <div className="topic-top"><span className="topic-number">{topic.number} / 04</span><span className="topic-icon" aria-hidden="true">{topic.icon}</span></div>
          <h3>{topic.name}</h3><p>{topic.detail}</p><span className="topic-link">Explore topic <span aria-hidden="true">↗</span></span>
        </a>)}</div>
      </section>

      <section className="closing-cta wrap"><div className="closing-mark" aria-hidden="true">↗</div><div><div className="eyebrow">READY WHEN YOU ARE</div><h2>Your next idea is <em>one click away.</em></h2></div><a className="button button--light" href="#regions">Find your starting point <span aria-hidden="true">→</span></a></section>
    </main>
    <Footer><div className="footer-inner wrap"><a className="footer-brand" href="#top">CompSciTrail<span>®</span></a><span>Computing science, one step at a time.</span><a href="#regions">Back to top ↑</a></div></Footer>
  </div>;
}
