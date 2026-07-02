Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Grzegorz Kania | Motorsport Photography</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700&display=swap" rel="stylesheet">

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Inter,sans-serif;
}

html{
scroll-behavior:smooth;
}

body{
background:#0d0d0d;
color:white;
}

header{

position:fixed;
top:0;
left:0;

width:100%;

padding:30px 70px;

display:flex;
justify-content:space-between;
align-items:center;

z-index:1000;

background:rgba(0,0,0,.25);
backdrop-filter:blur(10px);

}

.logo{

font-size:28px;
font-weight:700;
letter-spacing:5px;

}

nav{

display:flex;
gap:45px;

}

nav a{

color:white;
text-decoration:none;
font-size:15px;
font-weight:500;

position:relative;

}

nav a::after{

content:"";

position:absolute;

left:0;
bottom:-8px;

width:0%;
height:2px;

background:#e10600;

transition:.3s;

}

nav a:hover::after{

width:100%;

}

.hero{

height:100vh;

background:url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?q=80&w=1920") center center/cover;

display:flex;
justify-content:center;
align-items:center;

position:relative;

}

.hero::before{

content:"";

position:absolute;

inset:0;

background:rgba(0,0,0,.55);

}

.hero-content{

position:relative;

text-align:center;

z-index:2;

}

.hero h1{

font-size:90px;
letter-spacing:12px;

}

.hero p{

margin-top:15px;

font-size:22px;
color:#d8d8d8;

}

.button{

display:inline-block;

margin-top:40px;

padding:15px 45px;

border:2px solid white;

color:white;

text-decoration:none;

transition:.3s;

}

.button:hover{

background:white;
color:black;

}

section{

padding:120px 10%;

}

h2{

font-size:45px;

margin-bottom:50px;

letter-spacing:3px;

}

.grid{

display:grid;

grid-template-columns:repeat(auto-fit,minmax(350px,1fr));

gap:30px;

}

.card{

overflow:hidden;
border-radius:8px;

}

.card img{

width:100%;
display:block;

transition:.4s;

}

.card:hover img{

transform:scale(1.08);

}

footer{

padding:40px;

text-align:center;

color:#999;

border-top:1px solid #222;

}

</style>

</head>

<body>

<header>

<div class="logo">
Grzegorz Kania
</div>

<nav>

<a href="#portfolio">Portfolio</a>
<a href="#about">About</a>
<a href="#contact">Contact</a>

</nav>

</header>

<section class="hero">

<div class="hero-content">

<h1>GRZEGORZ KANIA</h1>

<p>Motorsport Photography</p>

<a href="#portfolio" class="button">
VIEW PORTFOLIO
</a>

</div>

</section>

<section id="portfolio">

<h2>SELECTED WORK</h2>

<div class="grid">

<div class="card">
<img src="https://picsum.photos/800/600?1">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?2">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?3">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?4">
</div>

</div>

</section>

<section id="about">

<h2>ABOUT</h2>

<p style="max-width:700px;line-height:1.8;font-size:18px;color:#cfcfcf">

Hi!  
I'm Grzegorz Kania, a Polish automotive and motorsport photographer.  
I capture racing events, track days and automotive culture with a focus on speed, emotion and detail.  
I also share work under the name <b>@pipi_tek</b> on Instagram.

</p>

</section>

<section id="contact">

<h2>CONTACT</h2>

<p>Email</p>
<p>your@email.com</p>

<br>

<p>Instagram</p>
<p>@pipi_tek</p>

</section>

<footer>

© 2025 Grzegorz Kania Photography

</footer>

</body>
</html>
SyntaxError: invalid decimal literal
<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Grzegorz Kania | Motorsport Photography</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700&display=swap" rel="stylesheet">

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Inter,sans-serif;
}

html{
scroll-behavior:smooth;
}

body{
background:#0d0d0d;
color:white;
}

header{

position:fixed;
top:0;
left:0;

width:100%;

padding:30px 70px;

display:flex;
justify-content:space-between;
align-items:center;

z-index:1000;

background:rgba(0,0,0,.25);
backdrop-filter:blur(10px);

}

.logo{

font-size:28px;
font-weight:700;
letter-spacing:5px;

}

nav{

display:flex;
gap:45px;

}

nav a{

color:white;
text-decoration:none;
font-size:15px;
font-weight:500;

position:relative;

}

nav a::after{

content:"";

position:absolute;

left:0;
bottom:-8px;

width:0%;
height:2px;

background:#e10600;

transition:.3s;

}

nav a:hover::after{

width:100%;

}

.hero{

height:100vh;

background:url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?q=80&w=1920") center center/cover;

display:flex;
justify-content:center;
align-items:center;

position:relative;

}

.hero::before{

content:"";

position:absolute;

inset:0;

background:rgba(0,0,0,.55);

}

.hero-content{

position:relative;

text-align:center;

z-index:2;

}

.hero h1{

font-size:90px;
letter-spacing:12px;

}

.hero p{

margin-top:15px;

font-size:22px;
color:#d8d8d8;

}

.button{

display:inline-block;

margin-top:40px;

padding:15px 45px;

border:2px solid white;

color:white;

text-decoration:none;

transition:.3s;

}

.button:hover{

background:white;
color:black;

}

section{

padding:120px 10%;

}

h2{

font-size:45px;

margin-bottom:50px;

letter-spacing:3px;

}

.grid{

display:grid;

grid-template-columns:repeat(auto-fit,minmax(350px,1fr));

gap:30px;

}

.card{

overflow:hidden;
border-radius:8px;

}

.card img{

width:100%;
display:block;

transition:.4s;

}

.card:hover img{

transform:scale(1.08);

}

footer{

padding:40px;

text-align:center;

color:#999;

border-top:1px solid #222;

}

</style>

</head>

<body>

<header>

<div class="logo">
Grzegorz Kania
</div>

<nav>

<a href="#portfolio">Portfolio</a>
<a href="#about">About</a>
<a href="#contact">Contact</a>

</nav>

</header>

<section class="hero">

<div class="hero-content">

<h1>GRZEGORZ KANIA</h1>

<p>Motorsport Photography</p>

<a href="#portfolio" class="button">
VIEW PORTFOLIO
</a>

</div>

</section>

<section id="portfolio">

<h2>SELECTED WORK</h2>

<div class="grid">

<div class="card">
<img src="https://picsum.photos/800/600?1">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?2">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?3">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?4">
</div>

</div>

</section>

<section id="about">

<h2>ABOUT</h2>

<p style="max-width:700px;line-height:1.8;font-size:18px;color:#cfcfcf">

Hi!
I'm Grzegorz Kania, a Polish automotive and motorsport photographer.
I capture racing events, track days and automotive culture with a focus on speed, emotion and detail.
I also share work under the name <b>@pipi_tek</b> on Instagram.

</p>

</section>

<section id="contact">

<h2>CONTACT</h2>

<p>Email</p>
<p>your@email.com</p>

<br>

<p>Instagram</p>
<p>@pipi_tek</p>

</section>

<footer>

© 2025 Grzegorz Kania Photography

</footer>

</body>
</html>
SyntaxError: invalid decimal literal
<!DOCTYPE html>
<html lang="en">
<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Grzegorz Kania | Motorsport Photography</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700&display=swap" rel="stylesheet">

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Inter,sans-serif;
}

html{
scroll-behavior:smooth;
}

body{
background:#0d0d0d;
color:white;
}

header{

position:fixed;
top:0;
left:0;

width:100%;

padding:30px 70px;

display:flex;
justify-content:space-between;
align-items:center;

z-index:1000;

background:rgba(0,0,0,.25);
backdrop-filter:blur(10px);

}

.logo{

font-size:28px;
font-weight:700;
letter-spacing:5px;

}

nav{

display:flex;
gap:45px;

}

nav a{

color:white;
text-decoration:none;
font-size:15px;
font-weight:500;

position:relative;

}

nav a::after{

content:"";

position:absolute;

left:0;
bottom:-8px;

width:0%;
height:2px;

background:#e10600;

transition:.3s;

}

nav a:hover::after{

width:100%;

}

.hero{

height:100vh;

background:url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?q=80&w=1920") center center/cover;

display:flex;
justify-content:center;
align-items:center;

position:relative;

}

.hero::before{

content:"";

position:absolute;

inset:0;

background:rgba(0,0,0,.55);

}

.hero-content{

position:relative;

text-align:center;

z-index:2;

}

.hero h1{

font-size:90px;
letter-spacing:12px;

}

.hero p{

margin-top:15px;

font-size:22px;
color:#d8d8d8;

}

.button{

display:inline-block;

margin-top:40px;

padding:15px 45px;

border:2px solid white;

color:white;

text-decoration:none;

transition:.3s;

}

.button:hover{

background:white;
color:black;

}

section{

padding:120px 10%;

}

h2{

font-size:45px;

margin-bottom:50px;

letter-spacing:3px;

}

.grid{

display:grid;

grid-template-columns:repeat(auto-fit,minmax(350px,1fr));

gap:30px;

}

.card{

overflow:hidden;
border-radius:8px;

}

.card img{

width:100%;
display:block;

transition:.4s;

}

.card:hover img{

transform:scale(1.08);

}

footer{

padding:40px;

text-align:center;

color:#999;

border-top:1px solid #222;

}

</style>

</head>

<body>

<header>

<div class="logo">
Grzegorz Kania
</div>

<nav>

<a href="#portfolio">Portfolio</a>
<a href="#about">About</a>
<a href="#contact">Contact</a>

</nav>

</header>

<section class="hero">

<div class="hero-content">

<h1>GRZEGORZ KANIA</h1>

<p>Motorsport Photography</p>

<a href="#portfolio" class="button">
VIEW PORTFOLIO
</a>

</div>

</section>

<section id="portfolio">

<h2>SELECTED WORK</h2>

<div class="grid">

<div class="card">
<img src="https://picsum.photos/800/600?1">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?2">
</div>

<div class="card">
<img src="https://picsum.photos/800/600?3">
</div>

<div class="card">
... <img src="https://picsum.photos/800/600?4">
... </div>
... 
... </div>
... 
... </section>
... 
... <section id="about">
... 
... <h2>ABOUT</h2>
... 
... <p style="max-width:700px;line-height:1.8;font-size:18px;color:#cfcfcf">
... 
... Hi!
... I'm Grzegorz Kania, a Polish automotive and motorsport photographer.
... I capture racing events, track days and automotive culture with a focus on speed, emotion and detail.
... I also share work under the name <b>@pipi_tek</b> on Instagram.
... 
... </p>
... 
... </section>
... 
... <section id="contact">
... 
... <h2>CONTACT</h2>
... 
... <p>Email</p>
... <p>your@email.com</p>
... 
... <br>
... 
... <p>Instagram</p>
... <p>@pipi_tek</p>
... 
... </section>
... 
... <footer>
... 
... © 2025 Grzegorz Kania Photography
... 
... </footer>
... 
... </body>
... </html>
>>> index.html
... style.css
