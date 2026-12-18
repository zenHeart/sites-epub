






<!DOCTYPE html>
<html class="no-js glue-flexbox  keyword-blog" lang="en-us" data-locale="en-us" data-version="pr20261214-1839">
    <head>
        
        <meta charset="utf-8" />
        <meta http-equiv="X-UA-Compatible" content="IE=edge" />
        <meta name="color-scheme" content="light dark" />
        <title>Gemini Helium: fast AI for high-volume workloads</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=1.0, minimum-scale=1.0" />
        <meta name="optimize_experiments" content="[]">

        
  




<!--Article Specific Metadata-->
<meta name="description" content="Google introduces Gemini Helium to power high-volume workflows and coding tasks with lower latency and costs. See what&#x27;s new."/>
<meta name="keywords" content="None"/>
<meta name="article-author" content="Koray Kavukcuoglu"/>
<meta name="robots" content="max-image-preview:large">

<!--Open Graph Metadata-->
<meta property="og:type" content="article" />
<meta property="og:title" content="Introducing Gemini Helium"/>

<meta property="og:description" content="Gemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks." />
<meta property="og:image" content="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__blog-cover.width-1300.png" />
<meta property="og:site_name" content="Google" />
<meta property="og:url" content="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" />
<meta property="article:publisher" content="https://www.facebook.com/Google/" />
<meta property="article:published_time" content="2026-12-18" />

<!--Twitter Card Metadata-->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:url" content="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" />
<meta name="twitter:title" content="Introducing Gemini Helium"/>
<meta name="twitter:description" content="Gemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks." />
<meta name="twitter:image:src" content="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__blog-cover.width-1300.png" />
<meta name="twitter:site" content="@google" />







        
  <meta name="page" content="87434" />
  <meta name="locale" content="en-us" />
  <meta name="published_time" content="2026-12-18T16:00:00+00:00" />
  <meta name="content_type" content="blogv2.articlepage" />
  <meta name="tags" content="Gemini models" />
  <meta name="authors" content="Koray Kavukcuoglu" />



        
        

        
        
  
  
  




        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        


        
        
        <link class="deferred-stylesheet" rel="preload" type="text/css" href="/static/keyword/css/blog/index.min.css?version=pr20261214-1839" as="style">
<noscript>
  <link rel="stylesheet" href="/static/keyword/css/blog/index.min.css?version=pr20261214-1839">
</noscript>

        <link class="deferred-stylesheet" rel="preload" type="text/css" href="https://fonts.googleapis.com/css?family=Google+Sans:400,500,600,700|Google+Sans+Flex:400,500,700|Product+Sans:400&amp;display=swap&amp;lang=en" as="style">
<noscript>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css?family=Google+Sans:400,500,600,700|Google+Sans+Flex:400,500,700|Product+Sans:400&amp;display=swap&amp;lang=en">
</noscript>

        <link class="deferred-stylesheet" rel="preload" type="text/css" href="https://www.gstatic.com/glue/cookienotificationbar/cookienotificationbar.min.css" as="style">
<noscript>
  <link rel="stylesheet" href="https://www.gstatic.com/glue/cookienotificationbar/cookienotificationbar.min.css">
</noscript>


        
        
        

	
        

        
  
            
        
  
  <link rel="stylesheet" type="text/css" href="/static/keyword/css/print/index.min.css?version=pr20261214-1839" media="print" />


        

<link rel="canonical" href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"/>

<link rel="icon" type="image/x-icon" href="/static/blogv2/images/favicon.ico?version=pr20261214-1839">
<link href="/static/blogv2/images/apple-touch-icon.png?version=pr20261214-1839" rel="apple-touch-icon">


  <link rel="alternate" hreflang="x-default" href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">

  <link rel="alternate" hreflang="en-us" href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">

  <link rel="alternate" hreflang="es" href="https://blog.google/intl/es-419/noticias-de-la-empresa/tecnologia/introducing-gemini-helium/">


        <meta property="gtm-tag" content="GTM-TRV24V">



        <!-- https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API -->


      </head>

    <body class="template-articlepage keyword-blog">
        
        <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TRV24V" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>


        


<div class="data-layer-init-data" data-ga4-analytics='
  {
    "event": "dataLayer_initialized",
    
      "page_name": "Gemini Helium: fast AI for high\u002Dvolume workloads",
    
    "experiments": "undefined",
    "locale": "en-us",
    "page_type": "blogv2 | article page",
    "primary_tag": "topics - gemini models",
    "secondary_tags": "undefined",
    
      "landing_page_tags": "undefined",
    
    
      "article_name": "Introducing Gemini Helium",
      "author_name": "Koray Kavukcuoglu",
    
    "publish_date": "2026-12-18|16:00",
    "hero_media": "iframe",
    
      "special_hero": "undefined",
    
    "days_since_published": "undefined",
    
      "content_category": "Topics - Gemini models",
    
    "word_count": "long 600+",
    "has_audio": "no",
    "has_video": "yes",
    "color_theme": "light"
  }'>
</div>

        

        <svg class="uni-svg-defs" width="0" height="0" style="position:absolute; width:0; height:0; overflow:hidden;" aria-hidden="true">
  <defs>
    <mask id="uni-spark-4c-mask" style="mask-type:alpha" maskUnits="userSpaceOnUse" x="0" y="0" width="14" height="14">
      <path d="M6.99902 0.507812C7.13501 0.507851 7.25382 0.600537 7.28711 0.732422C7.38892 1.13635 7.52126 1.53079 7.68652 1.91406C8.11701 2.91409 8.70808 3.78913 9.45801 4.53906C10.2083 5.28897 11.083 5.88007 12.083 6.31055C12.4665 6.47572 12.86 6.60818 13.2637 6.70996C13.3957 6.74316 13.4893 6.86193 13.4893 6.99805C13.4892 7.13413 13.3957 7.25294 13.2637 7.28613C12.8599 7.38792 12.4661 7.52037 12.083 7.68555C11.083 8.11603 10.2079 8.70709 9.45801 9.45703C8.70807 10.2073 8.11701 11.082 7.68652 12.082C7.52135 12.4655 7.3889 12.859 7.28711 13.2627C7.25392 13.3947 7.13511 13.4882 6.99902 13.4883C6.86291 13.4883 6.74414 13.3948 6.71094 13.2627C6.60915 12.859 6.47669 12.4651 6.31152 12.082C5.88105 11.082 5.29031 10.207 4.54004 9.45703C3.78974 8.7071 2.91507 8.11603 1.91504 7.68555C1.5314 7.52029 1.13733 7.38795 0.733398 7.28613C0.60151 7.25284 0.508825 7.13404 0.508789 6.99805C0.508789 6.86204 0.601504 6.74327 0.733398 6.70996C1.13732 6.60815 1.53177 6.47581 1.91504 6.31055C2.91509 5.88006 3.7901 5.289 4.54004 4.53906C5.28998 3.78912 5.88104 2.91411 6.31152 1.91406C6.47678 1.53043 6.60913 1.13635 6.71094 0.732422C6.74425 0.600531 6.86302 0.507812 6.99902 0.507812Z" fill="black"/>
      <path d="M6.99902 0.507812C7.13501 0.507851 7.25382 0.600537 7.28711 0.732422C7.38892 1.13635 7.52126 1.53079 7.68652 1.91406C8.11701 2.91409 8.70808 3.78913 9.45801 4.53906C10.2083 5.28897 11.083 5.88007 12.083 6.31055C12.4665 6.47572 12.86 6.60818 13.2637 6.70996C13.3957 6.74316 13.4893 6.86193 13.4893 6.99805C13.4892 7.13413 13.3957 7.25294 13.2637 7.28613C12.8599 7.38792 12.4661 7.52037 12.083 7.68555C11.083 8.11603 10.2079 8.70709 9.45801 9.45703C8.70807 10.2073 8.11701 11.082 7.68652 12.082C7.52135 12.4655 7.3889 12.859 7.28711 13.2627C7.25392 13.3947 7.13511 13.4882 6.99902 13.4883C6.86291 13.4883 6.74414 13.3948 6.71094 13.2627C6.60915 12.859 6.47669 12.4651 6.31152 12.082C5.88105 11.082 5.29031 10.207 4.54004 9.45703C3.78974 8.7071 2.91507 8.11603 1.91504 7.68555C1.5314 7.52029 1.13733 7.38795 0.733398 7.28613C0.60151 7.25284 0.508825 7.13404 0.508789 6.99805C0.508789 6.86204 0.601504 6.74327 0.733398 6.70996C1.13732 6.60815 1.53177 6.47581 1.91504 6.31055C2.91509 5.88006 3.7901 5.289 4.54004 4.53906C5.28998 3.78912 5.88104 2.91411 6.31152 1.91406C6.47678 1.53043 6.60913 1.13635 6.71094 0.732422C6.74425 0.600531 6.86302 0.507812 6.99902 0.507812Z" fill="url(#uni-spark-4c-paint0)"/>
    </mask>

    <filter id="uni-spark-4c-filter0" x="-3.45662" y="3.13713" width="7.85561" height="8.6437" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="0.49198" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter1" x="-2.49131" y="-7.546" width="16.9748" height="17.1389" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="2.37847" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter2" x="-3.64737" y="2.89364" width="15.8924" height="18.1854" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="2.02193" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter3" x="-3.64737" y="2.89364" width="15.8924" height="18.1854" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="2.02193" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter4" x="-3.46085" y="3.60068" width="15.9481" height="16.3026" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="2.02193" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter5" x="6.47649" y="-1.80378" width="15.0246" height="14.7521" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.92142" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter6" x="-6.27061" y="-0.0870199" width="10.8225" height="10.9162" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.06109" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter7" x="-7.22718" y="-2.76331" width="15.6663" height="15.7922" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.7508" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter8" x="2.131" y="-0.684428" width="15.7771" height="15.5095" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.5551" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter9" x="0.30029" y="0.402829" width="7.26466" height="7.47559" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="0.769289" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter10" x="2.82374" y="0.247572" width="8.97556" height="7.63767" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="0.84887" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter11" x="-2.59673" y="-5.75298" width="14.1729" height="13.8614" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.17532" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <filter id="uni-spark-4c-filter12" x="-2.32435" y="4.70006" width="11.1008" height="10.3147" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
      <feFlood flood-opacity="0" result="BackgroundImageFix"/>
      <feBlend mode="normal" in="SourceGraphic" in2="BackgroundImageFix" result="shape"/>
      <feGaussianBlur stdDeviation="1.45466" result="effect1_foregroundBlur_17771_12257"/>
    </filter>
    <linearGradient id="uni-spark-4c-paint0" x1="4.19868" y1="9.1928" x2="10.9405" y2="3.50884" gradientUnits="userSpaceOnUse">
      <stop stop-color="#3C90FF"/>
      <stop offset="0.27" stop-color="#3C90FF"/>
      <stop offset="0.776981" stop-color="#969DFF"/>
      <stop offset="1" stop-color="#BD99FE"/>
    </linearGradient>
    <linearGradient id="uni-spark-4c-paint1" x1="4.89424" y1="0" x2="4.89424" y2="9.04247" gradientUnits="userSpaceOnUse">
      <stop offset="0.75" stop-color="#3186FF"/>
      <stop offset="1" stop-color="#00A5B7"/>
    </linearGradient>
    <linearGradient id="uni-spark-4c-paint2" x1="3.93267" y1="1.43467" x2="3.93267" y2="6.84622" gradientUnits="userSpaceOnUse">
      <stop offset="0.120192" stop-color="#FF5A59"/>
      <stop offset="0.899038" stop-color="#FEC700"/>
    </linearGradient>
    <linearGradient id="uni-spark-4c-paint3" x1="6.23948" y1="3.71631" x2="7.60016" y2="5.28663" gradientUnits="userSpaceOnUse">
      <stop offset="0.321566" stop-color="#FE85DF"/>
      <stop offset="0.602767" stop-color="#9378FF"/>
      <stop offset="0.910378" stop-color="#3186FF"/>
    </linearGradient>
    <linearGradient id="uni-spark-4c-paint4" x1="6.68578" y1="2.5527" x2="-0.540806" y2="3.55631" gradientUnits="userSpaceOnUse">
      <stop offset="0.600962" stop-color="#FC413D"/>
      <stop offset="1" stop-color="#FF6B2B"/>
    </linearGradient>
    <linearGradient id="uni-spark-4c-paint5" x1="2.88101" y1="9.07635" x2="4.57563" y2="7.56988" gradientUnits="userSpaceOnUse">
      <stop offset="0.192308" stop-color="#FFE921"/>
      <stop offset="0.8125" stop-color="#88DE42"/>
    </linearGradient>
    <radialGradient id="gd-uni-icon-noteboooklm" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(5.7 24) rotate(-61.472) scale(19.0241 13.1919)">
      <stop stop-color="#4197E9"/>
      <stop offset="1" stop-color="#47EA93"/>
    </radialGradient>
  </defs>
</svg>


        



        
          


<div class="uni-nav__content-pusher"></div>
<header
  class="uni-nav redesign-patch uni-page--fullbleed uni-nav-article"
  data-content-type="blogv2 | article page"
  data-component="uni-header">
  <div class="uni-page">
    <nav class="uni-nav__container">
      
      <div class="uni-nav__jump-to-content-wrapper">
        <uni-cta href="#jump-content" class="uni-nav__jump-to-content" emphasis="medium">
          Skip to main content
        </uni-cta>
      </div>
      <div class="uni-nav__left" data-analytics-module='{
          "module_name": "main nav",
          "section_header": "News from Google"
        }'>
        <!-- Mobile Menu Toggle -->
        <button class="uni-nav__menu-btn uni-nav__menu-btn--open" aria-label="Open Menu" aria-expanded="false">
          <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#h-burger"></use>
</svg>

        </button>
        <button class="uni-nav__menu-btn uni-nav__menu-btn--close" aria-label="Close Menu"
          aria-expanded="false">
          <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-clear"></use>
</svg>

        </button>
        <!-- Logo -->
        
        
          <a href="/" class="uni-nav__logo" aria-label="News from Google" title="News from Google">
            <svg
  
  
  
  
  
  
  role="img"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#news-from-google-logo"></use>
</svg>

            <!-- SuperG Logo -->
            <img class="uni-nav__logo--super-g" src="/static/blogv2/images/super-g-aurora.svg?version=pr20261214-1839" alt="" width="30" height="30" aria-hidden="true">
          </a>
        
        
          <p class="uni-nav-article__article-title font-body-m">Introducing Gemini Helium</p>
        
      </div>
      

<div id="mobile-menu-overlay" class="uni-nav-mobile__wrapper" aria-hidden="true"
  data-analytics-module='{
      "module_name":"main nav",
      "section_header": "Mobile menu"
   }'>
  <nav
    class="uni-nav-mobile"
    aria-modal="true">
    <div class="uni-nav-mobile__container">
      <section class="uni-nav-mobile__section">
        <ul class="uni-nav-mobile__link-list">
          
            
            <li class="uni-nav-mobile__link-list-item">
              <button
                class="uni-nav-link uni-nav-link--full-width uni-nav-link--main-menu uni-nav-link--has-subnav font-body-xl"
                aria-expanded="false"
                aria-controls="mobile-subnav-1">
                Innovation &amp; AI
                <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

              </button>
            </li>
            
          
            
            <li class="uni-nav-mobile__link-list-item">
              <button
                class="uni-nav-link uni-nav-link--full-width uni-nav-link--main-menu uni-nav-link--has-subnav font-body-xl"
                aria-expanded="false"
                aria-controls="mobile-subnav-2">
                Products &amp; platforms
                <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

              </button>
            </li>
            
          
            
            <li class="uni-nav-mobile__link-list-item">
              <button
                class="uni-nav-link uni-nav-link--full-width uni-nav-link--main-menu uni-nav-link--has-subnav font-body-xl"
                aria-expanded="false"
                aria-controls="mobile-subnav-3">
                Company news
                <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

              </button>
            </li>
            
          
            
              <li class="uni-nav-mobile__link-list-item">
                <a href="/feed" class="uni-nav-link uni-nav-link--full-width uni-nav-link--main-menu font-body-xl">Feed</a>
              </li>
            
          
        </ul>
      </section>
      
        
          
          <section class="uni-nav-mobile__section">
            <uni-cta class="uni-nav__subscribe" href="/newsletter-subscribe/" emphasis="high"><span>Newsletter</span></uni-cta>
          </section>
        
      
      <div class="uni-nav-mobile__shape-container">
        <div class="uni-nav-mobile__shape" data-shape="pill"></div>
      </div>
    </div>
  </nav>
  
    
      

<div id="mobile-subnav-1" class="uni-nav-mobile-subnav" aria-hidden="true">
  <div class="uni-nav-mobile-subnav__container">
    <section class="uni-nav-mobile-subnav__header uni-nav-mobile__section uni-nav-mobile__section--divider">
      <button type="button" class="uni-nav-link uni-nav-mobile-subnav__back-btn font-body-xl" aria-label="Back">
        <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

        Back
      </button>
    </section>
    <section class="uni-nav-mobile__section uni-nav-mobile__section--intro">
      <h3 class="uni-nav-mobile__section-title font-h3">Innovation &amp; AI</h3>
      
      
        <uni-cta class="uni-nav-mobile__see-all-cta" href="/innovation-and-ai/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
          
            See all in Innovation &amp; AI
          
        </uni-cta>
      
    </section>

    <section class="uni-nav-mobile__section">
      <ul class="uni-nav-mobile__link-list">
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-1-1">
              Models &amp; Research
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-1-1">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/models-and-research/google-deepmind/"
                    data-navigation="models-research">
                    Google DeepMind
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/models-and-research/google-research/"
                    data-navigation="models-research">
                    Google Research
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/models-and-research/google-labs/"
                    data-navigation="models-research">
                    Google Labs
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/models-and-research/gemini-models/"
                    data-navigation="models-research">
                    Gemini models
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/models-and-research/quantum-computing/"
                    data-navigation="models-research">
                    Quantum computing
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/innovation-and-ai/models-and-research/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Models &amp; Research">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-1-2">
              Products
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-1-2">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/technology/developers-tools/"
                    data-navigation="products">
                    Developer tools
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/products/gemini-app/"
                    data-navigation="products">
                    Gemini app
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/products/gemini-notebook/"
                    data-navigation="products">
                    Gemini Notebook
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/innovation-and-ai/products/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Products">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-1-3">
              Infrastructure &amp; cloud
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-1-3">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/infrastructure-and-cloud/global-network/"
                    data-navigation="infrastructure-cloud">
                    Global network
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/infrastructure-and-cloud/google-cloud/"
                    data-navigation="infrastructure-cloud">
                    Google Cloud
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/innovation-and-ai/infrastructure-and-cloud/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Infrastructure &amp; cloud">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-1-4">
              Technology
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-1-4">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/technology/safety-security/"
                    data-navigation="technology">
                    Safety &amp; Security
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/technology/health/"
                    data-navigation="technology">
                    Health
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/innovation-and-ai/technology/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Technology">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
      </ul>
    </section>
    
      <hr class="uni-nav-mobile__divider"></hr>
      <section class="uni-nav-mobile__section">
        <p class="font-h6 uni-nav-mobile__section-title--small">Learn more:</p>
        <ul class="uni-nav-mobile__link-list">
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://deepmind.google/blog/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google DeepMind blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://research.google/blog/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google Research blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://developers.googleblog.com/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google Developers blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://cloud.google.com/blog" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google Cloud blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
        </ul>
      </section>
    
  </div>
  <div class="uni-nav-mobile__shape-container uni-nav-mobile__shape-container--subnav">
    <div class="uni-nav-mobile__shape uni-nav-mobile__shape--4-sided-cookie" data-shape="4-sided-cookie"></div>
  </div>
</div>

    
  
    
      

<div id="mobile-subnav-2" class="uni-nav-mobile-subnav" aria-hidden="true">
  <div class="uni-nav-mobile-subnav__container">
    <section class="uni-nav-mobile-subnav__header uni-nav-mobile__section uni-nav-mobile__section--divider">
      <button type="button" class="uni-nav-link uni-nav-mobile-subnav__back-btn font-body-xl" aria-label="Back">
        <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

        Back
      </button>
    </section>
    <section class="uni-nav-mobile__section uni-nav-mobile__section--intro">
      <h3 class="uni-nav-mobile__section-title font-h3">Products &amp; platforms</h3>
      
      
        <uni-cta class="uni-nav-mobile__see-all-cta" href="/products-and-platforms/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
          
            See all in Products &amp; platforms
          
        </uni-cta>
      
    </section>

    <section class="uni-nav-mobile__section">
      <ul class="uni-nav-mobile__link-list">
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-2-1">
              Products
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-2-1">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/search/"
                    data-navigation="products">
                    Search
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/maps/"
                    data-navigation="products">
                    Maps
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/chrome/"
                    data-navigation="products">
                    Chrome
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/photos/"
                    data-navigation="products">
                    Google Photos
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/workspace/"
                    data-navigation="products">
                    Google Workspace
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/education/"
                    data-navigation="products">
                    Learning &amp; Education
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/products/shopping/"
                    data-navigation="products">
                    Shopping
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/products-and-platforms/products/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Products">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-2-2">
              Platforms
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-2-2">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/platforms/android/"
                    data-navigation="platforms">
                    Android
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/platforms/google-play/"
                    data-navigation="platforms">
                    Google Play
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/platforms/wear-os/"
                    data-navigation="platforms">
                    Wear OS
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/products-and-platforms/platforms/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Platforms">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-2-3">
              Devices
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-2-3">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/devices/pixel/"
                    data-navigation="devices">
                    Pixel
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/devices/google-nest/"
                    data-navigation="devices">
                    Google Nest
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/devices/fitbit/"
                    data-navigation="devices">
                    Fitbit
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/devices/chromebooks/"
                    data-navigation="devices">
                    Chromebook
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/products-and-platforms/devices/googlebook/"
                    data-navigation="devices">
                    Googlebook
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/products-and-platforms/devices/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Devices">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
      </ul>
    </section>
    
      <hr class="uni-nav-mobile__divider"></hr>
      <section class="uni-nav-mobile__section">
        <p class="font-h6 uni-nav-mobile__section-title--small">Learn more:</p>
        <ul class="uni-nav-mobile__link-list">
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://blog.google/products/ads-commerce/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google Ads &amp; Commerce blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://blog.google/waze/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Waze blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://blog.youtube" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              YouTube blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
        </ul>
      </section>
    
  </div>
  <div class="uni-nav-mobile__shape-container uni-nav-mobile__shape-container--subnav">
    <div class="uni-nav-mobile__shape uni-nav-mobile__shape--8-leaf-clover" data-shape="8-leaf-clover"></div>
  </div>
</div>

    
  
    
      

<div id="mobile-subnav-3" class="uni-nav-mobile-subnav" aria-hidden="true">
  <div class="uni-nav-mobile-subnav__container">
    <section class="uni-nav-mobile-subnav__header uni-nav-mobile__section uni-nav-mobile__section--divider">
      <button type="button" class="uni-nav-link uni-nav-mobile-subnav__back-btn font-body-xl" aria-label="Back">
        <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

        Back
      </button>
    </section>
    <section class="uni-nav-mobile__section uni-nav-mobile__section--intro">
      <h3 class="uni-nav-mobile__section-title font-h3">Company news</h3>
      
      
        <uni-cta class="uni-nav-mobile__see-all-cta" href="/company-news/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
          
            See all in Company news
          
        </uni-cta>
      
    </section>

    <section class="uni-nav-mobile__section">
      <ul class="uni-nav-mobile__link-list">
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-3-1">
              Outreach &amp; initiatives
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-3-1">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/outreach-and-initiatives/creating-opportunity/"
                    data-navigation="outreach-initiatives">
                    Creating opportunity
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/technology/safety-security/"
                    data-navigation="outreach-initiatives">
                    Safety &amp; security
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/outreach-and-initiatives/google-org/"
                    data-navigation="outreach-initiatives">
                    Google.org
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/outreach-and-initiatives/public-policy/"
                    data-navigation="outreach-initiatives">
                    Public policy
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/outreach-and-initiatives/sustainability/"
                    data-navigation="outreach-initiatives">
                    Sustainability
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/innovation-and-ai/technology/health/"
                    data-navigation="outreach-initiatives">
                    Health
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/company-news/outreach-and-initiatives/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Outreach &amp; initiatives">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-3-2">
              Leadership
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-3-2">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/authors/sundar-pichai/"
                    data-navigation="leadership">
                    Sundar Pichai, CEO
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/authors/"
                    data-navigation="leadership">
                    More authors
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/authors/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Leadership">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
        <li class="uni-nav-mobile__link-list-item has-submenu">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--full-width uni-nav-mobile-subnav__sublist-trigger font-body-xl" aria-controls="mobile-subnav-sublist-3-3">
              Inside Google
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            <ul class="uni-nav-mobile-subnav__sublist" aria-hidden="true" id="mobile-subnav-sublist-3-3">
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/inside-google/around-the-globe/"
                    data-navigation="inside-google">
                    Around the globe
                    
                  </a>
                </li>
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  
                  <a class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--full-width font-body-m"
                    href="/company-news/inside-google/life-at-google/"
                    data-navigation="inside-google">
                    Life at Google
                    
                  </a>
                </li>
              
              
                <li class="uni-nav-mobile-subnav__sublist-item">
                  <a href="/company-news/inside-google/"
                    class="uni-nav-link uni-nav-link--sublist-mobile uni-nav-link--sublist font-body-m"
                    data-navigation="Inside Google">
                    See all
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>

                  </a>
                </li>
              
            </ul>
          
        </li>
      
      </ul>
    </section>
    
      <hr class="uni-nav-mobile__divider"></hr>
      <section class="uni-nav-mobile__section">
        <p class="font-h6 uni-nav-mobile__section-title--small">Learn more:</p>
        <ul class="uni-nav-mobile__link-list">
        
          <li class="uni-nav-mobile__link-list-item">
            <a href="https://blog.google/security/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
              Google Security blog
              <span class="uni-nav-link--learn-more-icon"><svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>
</span>
            </a>
          </li>
        
        </ul>
      </section>
    
  </div>
  <div class="uni-nav-mobile__shape-container uni-nav-mobile__shape-container--subnav">
    <div class="uni-nav-mobile__shape uni-nav-mobile__shape--4-leaf-clover" data-shape="4-leaf-clover"></div>
  </div>
</div>

    
  
    
  
</div>


      <div class="uni-nav__primary" data-analytics-module='{
          "module_name":"main nav",
          "section_header": "Desktop menu"
      }'>
        <ul class="uni-nav__list">
        
          <li class="uni-nav__item">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--desktop uni-nav-link--dropdown font-body-s" aria-expanded="false" aria-controls="desktop-nav-1" aria-haspopup="true">
              Innovation &amp; AI
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            

<div class="uni-nav-desktop uni-page--fullbleed" id="desktop-nav-1" role="region" aria-label="Innovation &amp; AI submenu" aria-hidden="true">
  <div class="uni-page">
    <div class="uni-nav-desktop__container uni-grid">
      <div class="uni-nav-desktop__header">
        <h3 class="uni-nav-desktop__title font-h3">Innovation &amp; AI</h3>
        
        
          <uni-cta class="uni-nav-desktop__see-all-cta" href="/innovation-and-ai/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
            
              See all in Innovation &amp; AI
            
          </uni-cta>
        
      </div>

      <div class="uni-nav-desktop__content">
        <ul class="uni-nav-desktop__list">
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-innovation-ai-1">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-innovation-ai-1">Models &amp; Research</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/models-and-research/google-deepmind/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google DeepMind 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/models-and-research/google-research/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Research 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/models-and-research/google-labs/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Labs 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/models-and-research/gemini-models/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Gemini models 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/models-and-research/quantum-computing/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Quantum computing 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/innovation-and-ai/models-and-research/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Models &amp; Research articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-innovation-ai-2">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-innovation-ai-2">Products</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/technology/developers-tools/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Developer tools 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/products/gemini-app/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Gemini app 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/products/gemini-notebook/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Gemini Notebook 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/innovation-and-ai/products/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Products articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-innovation-ai-3">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-innovation-ai-3">Infrastructure &amp; cloud</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/infrastructure-and-cloud/global-network/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Global network 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/infrastructure-and-cloud/google-cloud/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Cloud 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/innovation-and-ai/infrastructure-and-cloud/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Infrastructure &amp; cloud articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-innovation-ai-4">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-innovation-ai-4">Technology</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/technology/safety-security/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Safety &amp; Security 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/technology/health/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Health 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/innovation-and-ai/technology/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Technology articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
        </ul>
      </div>

      
        <div class="uni-nav-desktop__footer">
          
            <p class="font-h6 uni-nav-desktop__list-title--learn-more uni-nav-mobile__section-title--small">
              Learn more:
            </p>
            <div class="uni-nav-desktop__learn-more-links">
              
                <a href="https://deepmind.google/blog/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google DeepMind blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
                <a href="https://research.google/blog/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google Research blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
                <a href="https://developers.googleblog.com/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google Developers blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
                <a href="https://cloud.google.com/blog" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google Cloud blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
            </div>
          
        </div>
      
    </div>
  </div>
  
    <div class="uni-nav-desktop__shape-container">
      <div class="uni-nav-desktop__shape uni-nav-desktop__shape--4-sided-cookie" data-shape="4-sided-cookie"></div>
    </div>
  
</div>

          
          </li>
        
          <li class="uni-nav__item">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--desktop uni-nav-link--dropdown font-body-s" aria-expanded="false" aria-controls="desktop-nav-2" aria-haspopup="true">
              Products &amp; platforms
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            

<div class="uni-nav-desktop uni-page--fullbleed" id="desktop-nav-2" role="region" aria-label="Products &amp; platforms submenu" aria-hidden="true">
  <div class="uni-page">
    <div class="uni-nav-desktop__container uni-grid">
      <div class="uni-nav-desktop__header">
        <h3 class="uni-nav-desktop__title font-h3">Products &amp; platforms</h3>
        
        
          <uni-cta class="uni-nav-desktop__see-all-cta" href="/products-and-platforms/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
            
              See all in Products &amp; platforms
            
          </uni-cta>
        
      </div>

      <div class="uni-nav-desktop__content">
        <ul class="uni-nav-desktop__list">
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-products-platforms-1">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-products-platforms-1">Products</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/search/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Search 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/maps/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Maps 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/chrome/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Chrome 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/photos/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Photos 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/workspace/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Workspace 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/education/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Learning &amp; Education 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/products/shopping/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Shopping 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/products-and-platforms/products/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Products articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-products-platforms-2">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-products-platforms-2">Platforms</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/platforms/android/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Android 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/platforms/google-play/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Play 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/platforms/wear-os/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Wear OS 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/products-and-platforms/platforms/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Platforms articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-products-platforms-3">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-products-platforms-3">Devices</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/devices/pixel/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Pixel 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/devices/google-nest/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google Nest 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/devices/fitbit/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Fitbit 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/devices/chromebooks/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Chromebook 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/products-and-platforms/devices/googlebook/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Googlebook 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/products-and-platforms/devices/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Devices articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
        </ul>
      </div>

      
        <div class="uni-nav-desktop__footer">
          
            <p class="font-h6 uni-nav-desktop__list-title--learn-more uni-nav-mobile__section-title--small">
              Learn more:
            </p>
            <div class="uni-nav-desktop__learn-more-links">
              
                <a href="https://blog.google/products/ads-commerce/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google Ads &amp; Commerce blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
                <a href="https://blog.google/waze/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Waze blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
                <a href="https://blog.youtube" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>YouTube blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
            </div>
          
        </div>
      
    </div>
  </div>
  
    <div class="uni-nav-desktop__shape-container">
      <div class="uni-nav-desktop__shape uni-nav-desktop__shape--8-leaf-clover" data-shape="8-leaf-clover"></div>
    </div>
  
</div>

          
          </li>
        
          <li class="uni-nav__item">
          
            <button class="uni-nav-link uni-nav-link--expand uni-nav-link--desktop uni-nav-link--dropdown font-body-s" aria-expanded="false" aria-controls="desktop-nav-3" aria-haspopup="true">
              Company news
              <svg
  
  
  
  
  
  
  role="presentation"
  
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

            </button>
            

<div class="uni-nav-desktop uni-page--fullbleed" id="desktop-nav-3" role="region" aria-label="Company news submenu" aria-hidden="true">
  <div class="uni-page">
    <div class="uni-nav-desktop__container uni-grid">
      <div class="uni-nav-desktop__header">
        <h3 class="uni-nav-desktop__title font-h3">Company news</h3>
        
        
          <uni-cta class="uni-nav-desktop__see-all-cta" href="/company-news/" emphasis="medium" icon-id-right="arrow-forward" additional-class="uni-nav-link--subitem-cta">
            
              See all in Company news
            
          </uni-cta>
        
      </div>

      <div class="uni-nav-desktop__content">
        <ul class="uni-nav-desktop__list">
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-company-news-1">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-company-news-1">Outreach &amp; initiatives</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/outreach-and-initiatives/creating-opportunity/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Creating opportunity 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/technology/safety-security/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Safety &amp; security 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/outreach-and-initiatives/google-org/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Google.org 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/outreach-and-initiatives/public-policy/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Public policy 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/outreach-and-initiatives/sustainability/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Sustainability 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/innovation-and-ai/technology/health/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Health 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/company-news/outreach-and-initiatives/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Outreach &amp; initiatives articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-company-news-2">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-company-news-2">Leadership</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/authors/sundar-pichai/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Sundar Pichai, CEO 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/authors/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          More authors 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/authors/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Leadership articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
            <li class="uni-nav-desktop__item" role="group" aria-labelledby="desktop-nav-group-company-news-3">
              <p class="font-h6 uni-nav-desktop__list-title uni-nav-mobile__section-title--small" id="desktop-nav-group-company-news-3">Inside Google</p>

              
                <ul class="uni-nav-desktop__sublist">
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/inside-google/around-the-globe/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Around the globe 
                        </a>
                      
                    </li>
                  
                    <li class="uni-nav-desktop__subitem">
                      
                        
                        <a href="/company-news/inside-google/life-at-google/" class="uni-nav-link uni-nav-link--sublist uni-nav-link--full-width font-body-xl">
                          Life at Google 
                        </a>
                      
                    </li>
                   
                    <li class="uni-nav-desktop__subitem">
                      <a href="/company-news/inside-google/" class="uni-nav-link uni-nav-link--see-all font-body-xl" title="See all Inside Google articles">See all <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow-forward"></use>
</svg>
</a>
                    </li>
                  
                </ul>
              
            </li>
          
        </ul>
      </div>

      
        <div class="uni-nav-desktop__footer">
          
            <p class="font-h6 uni-nav-desktop__list-title--learn-more uni-nav-mobile__section-title--small">
              Learn more:
            </p>
            <div class="uni-nav-desktop__learn-more-links">
              
                <a href="https://blog.google/security/" class="uni-nav-link uni-nav-link--learn-more font-body-xl">
                  <span>Google Security blog</span>
                  <span class="uni-nav-link--learn-more-icon">
                    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#arrow_outward"></use>
</svg>

                  </span>
                </a>
              
            </div>
          
        </div>
      
    </div>
  </div>
  
    <div class="uni-nav-desktop__shape-container">
      <div class="uni-nav-desktop__shape uni-nav-desktop__shape--4-leaf-clover" data-shape="4-leaf-clover"></div>
    </div>
  
</div>

          
          </li>
        
          <li class="uni-nav__item">
          
            <a href="/feed" class="uni-nav-link uni-nav-link--desktop font-body-s">
              Feed
            </a>
          
          </li>
        
        </ul>
      </div>

      
        


<div class="uni-article-progress-bar slide-up" data-component="uni-progress-bar" role="none">
  <div class="uni-article-progress-bar__title uni-article-progress-bar__ellipsis">Introducing Gemini Helium</div>
  <div class="uni-article-progress-bar__social"
    data-analytics-module='{
      "module_name": "Progress Bar",
      "section_header": "Introducing Gemini Helium"
    }'
  >
    


<div class ="uni-social-share " data-component="uni-social-share-dropdown">
  <a class="uni-social-share__trigger" role="button" tabindex="0" aria-label="Share" aria-expanded="false">
    
    <svg
  
  class="h-c-icon h-c-icon--color-text"
  
  
  
  
  
  aria-hidden="true"
  title="Share"
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-share"></use>
</svg>

    <div class="uni-social-share__button">Share</div>
  </a>
  <div class="uni-social-share__dialog uni-social-share__content " aria-labelledby="social-share-icon">
    


<a aria-label="Share on X"
    class="article-share__link-text uni-click-tracker"
    href="https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
    target="_blank"
    data-ga4-method="twitter">
  <svg
  
  class="h-c-icon h-c-icon--social h-c-icon--30px"
  
  
  
  
  
  aria-hidden="true"
  
  viewBox="0 0 30 30"
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-x"></use>
</svg>

  <div class="article-share__title">x.com</div>
</a>

<a aria-label="Share on Facebook"
    class="article-share__link-text uni-click-tracker"
    href="https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
    target="_blank"
    data-ga4-method="facebook">
  <svg
  
  class="h-c-icon h-c-icon--social h-c-icon--30px"
  
  
  
  
  
  aria-hidden="true"
  
  viewBox="0 0 30 30"
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-facebook"></use>
</svg>

  <div class="article-share__title">Facebook</div>
</a>

<a aria-label="Share on LinkedIn"
    class="article-share__link-text uni-click-tracker"
    href="https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium"
    target="_blank"
    data-ga4-method="linkedin">
  <svg
  
  class="h-c-icon h-c-icon--social h-c-icon--30px"
  
  
  
  
  
  aria-hidden="true"
  
  viewBox="0 0 30 30"
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-linkedin"></use>
</svg>

  <div class="article-share__title">LinkedIn</div>
</a>

<a aria-label="Share with Email"
    class="article-share__link-text uni-click-tracker article-share__email"
    
      href="mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
    
    target="_blank"
    data-ga4-method="email">
  <svg
  
  class="h-c-icon h-c-icon--social h-c-icon--30px"
  
  
  
  
  
  aria-hidden="true"
  
  viewBox="0 0 30 30"
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-mail"></use>
</svg>

  <div class="article-share__title">Mail</div>
</a>

    


<div class="copy-link uni-copy-share uni-click-tracker"
  data-component="uni-copy-popup-component"
  data-ga4-analytics-share-copy-link
  data-ga4-method="Copy link">
  
  <button class="copy-link__trigger copy-link__trigger-text"
    data-ga4-method="Copy link"
    title="Copy link">
    <svg
  
  class="h-c-icon h-c-icon--color-text"
  
  
  
  
  role="presentation"
  
  title="Copy link"
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-link"></use>
</svg>

    <div class="copy-link__title">Copy link</div>
  </button>
  <div class="copy-link__dialog copy-link__content" uni-options='{"copyTextButton": "Copied"}' aria-hidden="true" tabindex="-1">
    <input class="h-c-copy copy-link__url" value="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" id="copy-link" readonly="readonly" type="text"/>
    <div class="copy-link__copy-message" role="status"></div>
  </div>
</div>

  </div>
</div>

  </div>
  <div class="uni-article-progress-bar__indicator hide-progress-bar"></div>
</div>

      

      <div class="uni-nav__actions">
        
























<uni-search-bar
  class="uni-search-bar"
  search-placeholder=""
  onboarding-text=""
  
  >
  <div slot="suggested-searches-slot">
    []
  </div>
</uni-search-bar>

        


<div class="uni-nav__item">
  <button
    type="button"
    class="uni-nav__action-btn uni-nav__action-btn--kebab uni-nav-link--dropdown"
    title='Secondary menu'
    aria-expanded="false"
    aria-haspopup="menu"
    aria-controls="header-kebab-dropdown"
    aria-label="Secondary menu"
    data-analytics-module='{
      "module_name": "main nav",
      "section_header": "Secondary menu"
    }'>
    <!-- Kebab Icon (3 vertical dots) -->
    <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-more-vert"></use>
</svg>

  </button>

  <!-- Kebab Dropdown Menu -->
  <div id="header-kebab-dropdown" class="uni-nav__dropdown-menu" aria-hidden="true"
    data-analytics-module='{
      "module_name": "main nav",
      "section_header": "Secondary menu"
    }'>
    <div class="uni-nav__dropdown-menu-inner">
      <span class="font-body-xs">Preferences</span>
      <ul class="uni-nav__dropdown-menu-link-list">
        <li>
          <div class="uni-nav__dropdown-menu-link uni-nav__dropdown-menu-link--select font-ctas" data-component="uni-lang-picker">
            <svg
  
  class="uni-lang-picker__world-icon"
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#language"></use>
</svg>

            


  <div data-component="uni-lang-picker" class="uni-lang-picker">
    <select
      name="language-picker"
      class="uni-lang-picker__select font-ctas uni-lang-picker--inside-menu"
      aria-label="Change Region">
      
      <option
        label="Global (English)"
        value="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
        lang="en-us"
        class="uni-lang-picker__option"
        
          selected="selected"
          data-selected-index="0"
        >
        Global (English)
      </option>
      
      <option
        label="Africa (English)"
        value="https://blog.google/intl/en-africa/"
        lang="en-africa"
        class="uni-lang-picker__option"
        >
        Africa (English)
      </option>
      
      <option
        label="Australia (English)"
        value="https://blog.google/intl/en-au/"
        lang="en-au"
        class="uni-lang-picker__option"
        >
        Australia (English)
      </option>
      
      <option
        label="Brasil (Português)"
        value="https://blog.google/intl/pt-br/"
        lang="pt-br"
        class="uni-lang-picker__option"
        >
        Brasil (Português)
      </option>
      
      <option
        label="Canada (English)"
        value="https://blog.google/intl/en-ca/"
        lang="en-ca"
        class="uni-lang-picker__option"
        >
        Canada (English)
      </option>
      
      <option
        label="Canada (Français)"
        value="https://blog.google/intl/fr-ca/"
        lang="fr-ca"
        class="uni-lang-picker__option"
        >
        Canada (Français)
      </option>
      
      <option
        label="Česko (Čeština)"
        value="https://blog.google/intl/cs-cz/"
        lang="cs-cz"
        class="uni-lang-picker__option"
        >
        Česko (Čeština)
      </option>
      
      <option
        label="Deutschland (Deutsch)"
        value="https://blog.google/intl/de-de/"
        lang="de-de"
        class="uni-lang-picker__option"
        >
        Deutschland (Deutsch)
      </option>
      
      <option
        label="España (Español)"
        value="https://blog.google/intl/es-es/"
        lang="es-es"
        class="uni-lang-picker__option"
        >
        España (Español)
      </option>
      
      <option
        label="France (Français)"
        value="https://blog.google/intl/fr-fr/"
        lang="fr-fr"
        class="uni-lang-picker__option"
        >
        France (Français)
      </option>
      
      <option
        label="Greece (Ελληνικά)"
        value="https://blog.google/intl/el-gr/"
        lang="el-gr"
        class="uni-lang-picker__option"
        >
        Greece (Ελληνικά)
      </option>
      
      <option
        label="India (English)"
        value="https://blog.google/intl/en-in/"
        lang="en-in"
        class="uni-lang-picker__option"
        >
        India (English)
      </option>
      
      <option
        label="Indonesia (Bahasa Indonesia)"
        value="https://blog.google/intl/id-id/"
        lang="id-id"
        class="uni-lang-picker__option"
        >
        Indonesia (Bahasa Indonesia)
      </option>
      
      <option
        label="Ireland (English)"
        value="https://blog.google/intl/en-ie/"
        lang="en-ie"
        class="uni-lang-picker__option"
        >
        Ireland (English)
      </option>
      
      <option
        label="Italia (Italiano)"
        value="https://blog.google/intl/it-it/"
        lang="it-it"
        class="uni-lang-picker__option"
        >
        Italia (Italiano)
      </option>
      
      <option
        label="日本 (日本語)"
        value="https://blog.google/intl/ja-jp/"
        lang="ja-jp"
        class="uni-lang-picker__option"
        >
        日本 (日本語)
      </option>
      
      <option
        label="대한민국 (한국어)"
        value="https://blog.google/intl/ko-kr/"
        lang="ko-kr"
        class="uni-lang-picker__option"
        >
        대한민국 (한국어)
      </option>
      
      <option
        label="Latinoamérica (Español)"
        value="https://blog.google/intl/es-419/noticias-de-la-empresa/tecnologia/introducing-gemini-helium/"
        lang="es-419"
        class="uni-lang-picker__option"
        >
        Latinoamérica (Español)
      </option>
      
      <option
        label="Malaysia (English)"
        value="https://blog.google/intl/en-my/"
        lang="en-my"
        class="uni-lang-picker__option"
        >
        Malaysia (English)
      </option>
      
      <option
        label="الشرق الأوسط وشمال أفريقيا (اللغة العربية)"
        value="https://blog.google/intl/ar-mena/"
        lang="ar-mena"
        class="uni-lang-picker__option"
        >
        الشرق الأوسط وشمال أفريقيا (اللغة العربية)
      </option>
      
      <option
        label="MENA (English)"
        value="https://blog.google/intl/en-mena/"
        lang="en-mena"
        class="uni-lang-picker__option"
        >
        MENA (English)
      </option>
      
      <option
        label="Nederlands (Nederland)"
        value="https://blog.google/intl/nl-nl/"
        lang="nl-nl"
        class="uni-lang-picker__option"
        >
        Nederlands (Nederland)
      </option>
      
      <option
        label="New Zealand (English)"
        value="https://blog.google/intl/en-nz/"
        lang="en-nz"
        class="uni-lang-picker__option"
        >
        New Zealand (English)
      </option>
      
      <option
        label="Polska (Polski)"
        value="https://blog.google/intl/pl-pl/"
        lang="pl-pl"
        class="uni-lang-picker__option"
        >
        Polska (Polski)
      </option>
      
      <option
        label="Portugal (Português)"
        value="https://blog.google/intl/pt-pt/"
        lang="pt-pt"
        class="uni-lang-picker__option"
        >
        Portugal (Português)
      </option>
      
      <option
        label="România (Română)"
        value="https://blog.google/intl/ro-ro/"
        lang="ro-ro"
        class="uni-lang-picker__option"
        >
        România (Română)
      </option>
      
      <option
        label="Sverige (Svenska)"
        value="https://blog.google/intl/sv-se/"
        lang="sv-se"
        class="uni-lang-picker__option"
        >
        Sverige (Svenska)
      </option>
      
      <option
        label="ประเทศไทย (ไทย)"
        value="https://blog.google/intl/th-th/"
        lang="th-th"
        class="uni-lang-picker__option"
        >
        ประเทศไทย (ไทย)
      </option>
      
      <option
        label="Türkiye (Türkçe)"
        value="https://blog.google/intl/tr-tr/"
        lang="tr-tr"
        class="uni-lang-picker__option"
        >
        Türkiye (Türkçe)
      </option>
      
      <option
        label="台灣 (中文)"
        value="https://blog.google/intl/zh-tw/"
        lang="zh-tw"
        class="uni-lang-picker__option"
        >
        台灣 (中文)
      </option>
      
    </select>
    <span class="uni-lang-picker__chevron">
      <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#expand_more"></use>
</svg>

    </span>
  </div>

          </div>
        </li>
        <li>
          <button
            type="button"
            class="uni-nav__dropdown-menu-link font-ctas"
            data-component="uni-theme-toggle"
            aria-label="Switch to Dark mode"
            data-dark-aria-label="Switch to Dark mode"
            data-light-aria-label="Switch to Light mode">
            <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#dark_mode"></use>
</svg>

            <span class="uni-theme-toggle__text" data-dark-text="Dark mode" data-light-text="Light mode">Dark mode</span>
          </button>
        </li>
      </ul>
      <span class="font-body-xs">Links</span>
      <ul class="uni-nav__dropdown-menu-link-list">
        <li>
          
            <a class="uni-nav__dropdown-menu-link font-ctas" href="/image-library/"
              title="Images"><svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#photo-library"></use>
</svg>
Images</a>
          
        </li>
        <li>
          <a
            href="/rss/"
            class="uni-nav__dropdown-menu-link font-ctas">
              <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#rss-feed"></use>
</svg>
RSS feed</a>
        </li>
      </ul>
    </div>
  </div>

  <!-- Share Dropdown Menu -->
  
  <div class="uni-share-dropdown" data-component="uni-share-dropdown" data-analytics-module='{
         "module_name": "Progress Bar",
         "section_header": "Introducing Gemini Helium"
       }'>
    <button
      aria-label="Share"
      aria-expanded="false"
      aria-haspopup="menu"
      aria-controls="header-share-dropdown"
      data-ga4-analytics-share-dropdown-click
      class="uni-share-dropdown__trigger uni-nav__action-btn uni-nav__action-btn--share">
      <!-- Share Icon -->
      <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#share"></use>
</svg>

    </button>
    <div id="header-share-dropdown" class="uni-share-dropdown__menu " aria-hidden="true">
  <div class="uni-share-dropdown__menu-inner">
    <ul class="uni-share-dropdown__menu-link-list uni-social-share">
      


<li>
  <a aria-label="Share on X"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="twitter">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-x"></use>
</svg>

    <span>x.com</span>
  </a>
</li>

<li>
  <a aria-label="Share on Facebook"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="facebook">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-facebook"></use>
</svg>

    <span>Facebook</span>
  </a>
</li>

<li>
  <a aria-label="Share on LinkedIn"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium"
      target="_blank"
      data-ga4-method="linkedin">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-linkedin"></use>
</svg>

    <span>LinkedIn</span>
  </a>
</li>

<li>
  <a aria-label="Share with Email"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      
        href="mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      
      target="_blank"
      data-ga4-method="email">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-mail"></use>
</svg>

    <span>Mail</span>
  </a>
</li>

<li data-component="uni-copy-popup-component">
  <button aria-label="Copy link"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker uni-copy-share"
      data-ga4-analytics-share-copy-link
      data-ga4-method="Copy link"
      data-copy-text="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-link"></use>
</svg>

    <span>Copy link</span>
  </button>
  <div class="uni-share-dropdown__copy-toast" uni-options='{"copyTextButton": "Copied"}' aria-hidden="true" tabindex="-1">
    <span class="uni-share-dropdown__copy-toast-message font-body-xs" role="status"></span>
  </div>
</li>

    </ul>
  </div>
</div>

  </div>
  
</div>

        
          
            
            <uni-cta class="uni-nav__subscribe" emphasis="high"><span>Newsletter</span></uni-cta>
          
        
      </div>
    </nav>
  </div>
  
    <div class="uni-nav__progress-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100"></div>
  
</header>

        

        
        <main id="jump-content" class="site-content" tabindex="-1">
            
    
    

    <article class="uni-article-wrapper"
      data-hero-type="standard"
      data-gradient-overlay="none"
      data-content-position="middle-center"
      data-abstract-text-size="large"
      data-enable-abstract-animation="true">

    
      









<section class="uni-article-hero uni-article-hero--blue"
  data-hero-type="standard"
  data-gradient-overlay="none"
  data-content-position="middle-center"
  data-abstract-text-size="large"
  data-enable-abstract-animation="true"
  data-analytics-module='{
    "module_name": "Hero Menu",
    "section_header": "Introducing Gemini Helium"
  }'>

  <div class="uni-page--fullbleed uni-article-hero__container">
    
    <div class="uni-page">
      
        <div class="uni-grid uni-article-hero__header">
          
            <div class="uni-grid__col--span-4 uni-grid__col--span-12-tablet uni-grid__col--start-3-desktop uni-grid__col--span-8-desktop uni-article-hero__breadcrumb">
              


    









  <uni-breadcrumbs class="uni-breadcrumb__container uni-grid__col--span-4 uni-grid__col--span-8-tablet uni-grid__col--start-3-tablet">
    <button class="uni-breadcrumb__prev-btn hide" aria-label="Previous">
      <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#uni-icon-chevron-right"></use>
</svg>

    </button>
    <div class="uni-breadcrumb__focusable uni-breadcrumb__focusable--start"></div>
    <nav aria-label="Breadcrumb" class="breadcrumb uni-breadcrumb__scrollable">
      <span class="uni-breadcrumb__label">Breadcrumb</span>
      <ol data-analytics-module='{
        "module_name": "breadcrumbs",
        "section_header": "Introducing Gemini Helium"
      }'>
      
        <li>
        
          <a href="https://blog.google/"
            class="uni-breadcrumb__button uni-breadcrumb__button--homepage font-body-s"
            title="News from Google"
            

data-ga4-analytics-landing-lead='{
  "event": "landing_page_lead",
  "link_text": "News from Google"
}'
>
            Home
          </a>
        
        </li>
      
        <li>
        
        <svg
  
  class="uni-breadcrumb__chevron"
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#uni-icon-chevron-right"></use>
</svg>

          
            <a href="https://blog.google/innovation-and-ai/"
              class="uni-breadcrumb__button font-body-s"
              

data-ga4-analytics-landing-lead='{
  "event": "landing_page_lead",
  "link_text": "Innovation \u0026 AI"
}'
>
                Innovation &amp; AI
            </a>
          
        
        </li>
      
        <li>
        
        <svg
  
  class="uni-breadcrumb__chevron"
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#uni-icon-chevron-right"></use>
</svg>

          
            <a href="https://blog.google/innovation-and-ai/models-and-research/"
              class="uni-breadcrumb__button font-body-s"
              

data-ga4-analytics-landing-lead='{
  "event": "landing_page_lead",
  "link_text": "Models \u0026 research"
}'
>
                Models &amp; research
            </a>
          
        
        </li>
      
        <li>
        
        <svg
  
  class="uni-breadcrumb__chevron"
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#uni-icon-chevron-right"></use>
</svg>

          
            <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/"
              class="uni-breadcrumb__button font-body-s"
              

data-ga4-analytics-landing-lead='{
  "event": "landing_page_lead",
  "link_text": "Gemini Models"
}'
>
                Gemini Models
            </a>
          
        
        </li>
      
      
      
      </ol>
    </nav>
    <div class="uni-breadcrumb__focusable uni-breadcrumb__focusable--end"></div>
    <button class="uni-breadcrumb__next-btn hide" aria-label="Next">
      <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#uni-icon-chevron-right"></use>
</svg>

    </button>
  </uni-breadcrumbs>


            </div>
          
        </div>
      
      
      <div class="uni-grid uni-article-hero__content-grid">
        <div class="uni-grid__col--span-4 uni-grid__col--span-12-tablet uni-grid__col--span-8-desktop uni-grid__col--start-3-desktop uni-article-hero__main-content">
          <h1 class="uni-article-hero__title font-h1">Introducing Gemini Helium</h1>

          <div class="uni-article-hero__meta-wrapper">
            <div class="uni-article-hero__meta-header">
              
              <div class="uni-article-hero__meta-aside">
                
                  <p class="uni-article-hero__date font-body-s">Dec 18, 2026</p>
                
                
                  <span class="uni-article-hero__meta-aside-divider font-body-s">|</span>
                
                
                  <uni-reading-time class="uni-article-hero__reading-time font-body-s"></uni-reading-time>
                
              </div>
              <!-- Share Dropdown Menu -->
              <div class="uni-share-dropdown uni-article-hero__meta-aside-share" data-component="uni-share-dropdown">
                <uni-cta
                  emphasis="low"
                  aria-label="Share"
                  aria-expanded="false"
                  aria-haspopup="menu"
                  aria-controls="article-hero-share-dropdown-1"
                  icon-id-right="share"
                  data-ga4-analytics-share-dropdown-click
                  class="uni-share-dropdown__trigger">
                </uni-cta>
                <div id="article-hero-share-dropdown-1" class="uni-share-dropdown__menu " aria-hidden="true">
  <div class="uni-share-dropdown__menu-inner">
    <ul class="uni-share-dropdown__menu-link-list uni-social-share">
      


<li>
  <a aria-label="Share on X"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="twitter">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-x"></use>
</svg>

    <span>x.com</span>
  </a>
</li>

<li>
  <a aria-label="Share on Facebook"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="facebook">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-facebook"></use>
</svg>

    <span>Facebook</span>
  </a>
</li>

<li>
  <a aria-label="Share on LinkedIn"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium"
      target="_blank"
      data-ga4-method="linkedin">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-linkedin"></use>
</svg>

    <span>LinkedIn</span>
  </a>
</li>

<li>
  <a aria-label="Share with Email"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      
        href="mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      
      target="_blank"
      data-ga4-method="email">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-mail"></use>
</svg>

    <span>Mail</span>
  </a>
</li>

<li data-component="uni-copy-popup-component">
  <button aria-label="Copy link"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker uni-copy-share"
      data-ga4-analytics-share-copy-link
      data-ga4-method="Copy link"
      data-copy-text="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-link"></use>
</svg>

    <span>Copy link</span>
  </button>
  <div class="uni-share-dropdown__copy-toast" uni-options='{"copyTextButton": "Copied"}' aria-hidden="true" tabindex="-1">
    <span class="uni-share-dropdown__copy-toast-message font-body-xs" role="status"></span>
  </div>
</li>

    </ul>
  </div>
</div>

              </div>
            </div>


            
            
              <div class="uni-article-hero__abstract font-body-xl">
                <div class="rich-text"><p data-block-key="3tnf4">Bringing best-in-class intelligence with speed and efficiency for high volume workflows</p></div>
              </div>
            
          </div>

          <hr class="uni-article-hero__divider">

          
          <div class="uni-article-hero__authors-actions">
            <div class="uni-article-hero__authors-wrapper">
              
                

<div class="uni-article-hero__authors uni-grid">
  
    
    <div class="uni-article-hero__author uni-article-hero__author--one-author">
      <div class="uni-article-hero__author-info">
        
          
          <a href="https://blog.google/authors/koray-kavukcuoglu/" class="uni-article-hero__author-link">
        
            <p class="uni-article-hero__author-name font-author-name">Koray Kavukcuoglu</p>
            
              
                <p class="uni-article-hero__author-title font-author-info">SVP, Google DeepMind and Chief AI Architect, Google</p>
              
            
        
          </a>
        
      </div>
    </div>
  
</div>

              
            </div>

            <div class="uni-article-hero__actions-wrapper">
              <!-- Share Dropdown Menu -->
              <div class="uni-share-dropdown uni-article-hero__actions-share" data-component="uni-share-dropdown">
                <uni-cta
                  emphasis="low"
                  aria-label="Share"
                  aria-expanded="false"
                  aria-haspopup="menu"
                  aria-controls="article-hero-share-dropdown-2"
                  icon-id-left="share"
                  data-ga4-analytics-share-dropdown-click
                  class="uni-share-dropdown__trigger">
                  Share
                </uni-cta>
                <div id="article-hero-share-dropdown-2" class="uni-share-dropdown__menu " aria-hidden="true">
  <div class="uni-share-dropdown__menu-inner">
    <ul class="uni-share-dropdown__menu-link-list uni-social-share">
      


<li>
  <a aria-label="Share on X"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://twitter.com/intent/tweet?text=Introducing%20Gemini%20Helium%20%40google&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="twitter">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-x"></use>
</svg>

    <span>x.com</span>
  </a>
</li>

<li>
  <a aria-label="Share on Facebook"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.facebook.com/sharer/sharer.php?caption=Introducing%20Gemini%20Helium&u=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      target="_blank"
      data-ga4-method="facebook">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-facebook"></use>
</svg>

    <span>Facebook</span>
  </a>
</li>

<li>
  <a aria-label="Share on LinkedIn"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      href="https://www.linkedin.com/shareArticle?mini=true&url=https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/&title=Introducing%20Gemini%20Helium"
      target="_blank"
      data-ga4-method="linkedin">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-linkedin"></use>
</svg>

    <span>LinkedIn</span>
  </a>
</li>

<li>
  <a aria-label="Share with Email"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker"
      
        href="mailto:?subject=Introducing%20Gemini%20Helium&body=Check out this article on the Keyword:%0A%0AIntroducing%20Gemini%20Helium%0A%0AGemini Helium brings best-in-class intelligence speed and efficiency to high-volume workloads, parallel subagents, and everyday tasks.%0A%0Ahttps://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
      
      target="_blank"
      data-ga4-method="email">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-mail"></use>
</svg>

    <span>Mail</span>
  </a>
</li>

<li data-component="uni-copy-popup-component">
  <button aria-label="Copy link"
      class="uni-share-dropdown__menu-link font-ctas uni-click-tracker uni-copy-share"
      data-ga4-analytics-share-copy-link
      data-ga4-method="Copy link"
      data-copy-text="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">
    <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#social-link"></use>
</svg>

    <span>Copy link</span>
  </button>
  <div class="uni-share-dropdown__copy-toast" uni-options='{"copyTextButton": "Copied"}' aria-hidden="true" tabindex="-1">
    <span class="uni-share-dropdown__copy-toast-message font-body-xs" role="status"></span>
  </div>
</li>

    </ul>
  </div>
</div>

              </div>
            </div>
          </div>
          <hr class="uni-article-hero__divider">
        </div>
      </div>
    </div>

    
    <div class="uni-article-hero__media-slot uni-article-hero__media-slot--iframe">
      
        <div class="uni-dynamic-iframe" data-component="uni-dynamic-iframe">
  <div
    class="uni-dynamic-iframe__aspect-ratio"
    data-analytics-module='{
      "module_name": "Embedded Iframe Service",
      "section_header": "Introducing Gemini Helium"
    }'
  >
    <div class="uni-shape-spinner" aria-hidden="true"></div>
    <iframe
      data-iframe-src="https://storage.googleapis.com/deepmind-media/DeepMind.com/Components/brand/b1QFmN/index.html"
      title="a hero image that reads Gemini Helium"
      class="uni-dynamic-iframe__iframe"
      allow="autoplay; encrypted-media; fullscreen"
      sandbox="allow-scripts allow-same-origin"
      credentialless
      allowfullscreen></iframe>
    <noscript>
      <iframe
        src="https://storage.googleapis.com/deepmind-media/DeepMind.com/Components/brand/b1QFmN/index.html"
        title="a hero image that reads Gemini Helium"
        class="uni-dynamic-iframe__iframe"
        allow="autoplay; encrypted-media; fullscreen"
        sandbox="allow-scripts allow-same-origin"
        credentialless
        allowfullscreen></iframe>
    </noscript>
  </div>
  
</div>

      
    </div>
  </div>
</section>

    
    <div class="uni-page uni-grid article-container__ai-box-container">
      <div class="article-container__ai-box uni-grid__col--layout-6">
        
        
          
            


<div class="uni-ai-summary "
  data-component="uni-ai-generated-summary"
  data-analytics-module='{
    "event": "module_impression",
    "module_name": "ai_summary",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <div class="uni-ai-summary__btn-container">
    <button class="uni-ai-summary__btn font-ctas" aria-expanded="false" aria-controls="uni-ai-summary-dropdown">
      <span class="uni-ai-summary__icon-wrapper">
        <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#summarize-gd"></use>
</svg>

      </span>
      <span class="uni-ai-summary__btn-text font-ctas">
        Read AI-generated summary
        <span class="uni-ai-summary__icon-wrapper uni-ai-summary__icon-wrapper--chevron">
          <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

        </span>
      </span>
    </button>

    <div id="uni-ai-summary-dropdown" class="uni-ai-summary__dropdown" aria-hidden="true">
      <div class="uni-ai-summary__dropdown-inner">
        
          <div class="uni-ai-summary__summary active" data-summary-id="ai_summary_1">
            <div class="uni-ai-summary__copy font-h6">
              <p>We're introducing Gemini Helium, our newest model built for speed, efficiency, and high-volume tasks. It delivers stronger performance at lower latency and cost, helping you complete complex coding, multi-step workflows, and everyday to-dos much faster. You can start building with Helium today in the Gemini API and Google AI Studio, or try it directly in the Gemini app and Google Search.</p>
            </div>
            <small class="uni-ai-summary__legal font-body-xs">
              Summaries were generated by Google AI. Generative AI is experimental.
            </small>
          </div>
        
          <div class="uni-ai-summary__summary " data-summary-id="ai_summary_2">
            <div class="uni-ai-summary__copy font-h6">
              <ul>
<li>We're introducing Gemini Helium, our new model built for fast, cost-effective, and complex everyday tasks.</li>
<li>It delivers top-tier intelligence while using over 40% fewer output tokens than Gemini Hydrogen.</li>
<li>Helium cuts live coding costs by up to 30% and helps developers build secure code.</li>
<li>You can start building with Helium today in the Gemini API, Google AI Studio, and Gemini.</li>
</ul>
            </div>
            <small class="uni-ai-summary__legal font-body-xs">
              Summaries were generated by Google AI. Generative AI is experimental.
            </small>
          </div>
        
          <div class="uni-ai-summary__summary " data-summary-id="ai_summary_3">
            <div class="uni-ai-summary__copy font-h6">
              <p>We're introducing Gemini Helium, our newest AI model built to handle complex, multi-step tasks faster and at lower cost. It can help you tackle projects from start to finish, like comparing insurance quotes, organizing messy meeting notes, and writing software code. It thinks quickly, makes fewer mistakes, and delivers more reliable answers for everyday questions. You can try Gemini Helium today in the Gemini app and Google Search.</p>
            </div>
            <small class="uni-ai-summary__legal font-body-xs">
              Summaries were generated by Google AI. Generative AI is experimental.
            </small>
          </div>
        

        
        <div class="uni-ai-summary__explore">
          <h4 class="uni-ai-summary__explore-title font-h6">
            Explore other styles:
          </h4>
          <ul class="uni-ai-summary__chips">
            
            <li>
              <button class="uni-ai-summary__chip-btn font-body-s" aria-label="General summary" data-summary-id="ai_summary_1" aria-pressed="true">
                
                  <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#summarize_auto"></use>
</svg>

                
                <span class="uni-ai-summary__chip-text" aria-hidden="true">
                  General summary
                </span>
              </button>
            </li>
            
            <li>
              <button class="uni-ai-summary__chip-btn font-body-s" aria-label="Bullet points" data-summary-id="ai_summary_2" >
                
                  <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#format_list_bulleted"></use>
</svg>

                
                <span class="uni-ai-summary__chip-text" aria-hidden="true">
                  Bullet points
                </span>
              </button>
            </li>
            
            <li>
              <button class="uni-ai-summary__chip-btn font-body-s" aria-label="Basic explainer" data-summary-id="ai_summary_3" >
                
                  <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#text_snippet"></use>
</svg>

                
                <span class="uni-ai-summary__chip-text" aria-hidden="true">
                  Basic explainer
                </span>
              </button>
            </li>
            
          </ul>
        </div>
        
      </div>
    </div>
  </div>
</div>

          
        
      </div>
    </div>
    
    <section class="uni-container article-container">
      
        
          <div class="article-sidebar article-sidebar--desktop" data-component="uni-article-sidebar">
            
              
              

<div class="uni-page uni-grid uni-article-jumplinks__layout">
  <uni-article-jumplinks
    class="uni-article-jumplinks uni-grid__col--span-12 uni-grid__col--span-2-desktop"
    heading="In this article"
    data-analytics-module='{
      "module_name": "Article Jumplinks",
      "section_header": "Introducing Gemini Helium"
    }'>
    <details class="uni-article-jumplinks__wrapper" open>
      <summary class="uni-article-jumplinks__toggle font-eyebrow">
        <span>In this article</span>
        <svg
  
  class="icon"
  
  
  height="24"
  
  role="presentation"
  aria-hidden="true"
  
  
  width="24"
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#mi-expand"></use>
</svg>

      </summary>
      <hr
        class="uni-article-jumplinks__divider"
        aria-hidden="true"
        role="presentation" />
      <nav aria-label="In this article">
        <ul class="uni-article-jumplinks__list">
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#available"
              data-component="uni-article-jumplink">
              Gemini Helium is available
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#coding"
              data-component="uni-article-jumplink">
              Fast, disciplined coding and subagent execution
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#automation"
              data-component="uni-article-jumplink">
              Sharper knowledge work and more reliable workflow automation
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#app"
              data-component="uni-article-jumplink">
              Faster, everyday help in the Gemini app
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#thinking-levels"
              data-component="uni-article-jumplink">
              Better cost and performance across thinking levels
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#scale"
              data-component="uni-article-jumplink">
              Designed for safe, dependable execution at scale
            </a>
          </li>
          
          <li class="uni-article-jumplinks__item">
            <a
              class="uni-article-jumplinks__anchor font-body-s"
              href="#helium"
              data-component="uni-article-jumplink">
              Gemini Helium, available to everyone today
            </a>
          </li>
          
        </ul>
      </nav>
    </details>
  </uni-article-jumplinks>
</div>

            
            
              
            
          </div>
        
        
        <div class="uni-content uni-blog-article-container article-container__content"
            data-reading-time="true"
            data-reveal-animation="true"
            data-component="uni-article-body">

          
          
<!--article text-->

  
    <div class="uni-page uni-grid">
  <section
    id="available"
    aria-label="Gemini Helium is available"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><p data-block-key="yi7o5">Today, we’re introducing Gemini Helium — bringing best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents, and complex everyday tasks.</p><p data-block-key="3ltfc">Compared to Gemini Hydrogen, Helium delivers stronger performance with lower latency and cost. At its default thinking setting, it matches Hydrogen’s top intelligence score while using over 40% fewer output tokens. And in our internal live coding tests, it lowers estimated costs by 20% to 30% at medium thinking and completes coding turns up to two times faster at xhigh.</p><p data-block-key="civ6h">These gains carry straight into real-world work. It leads its class for multi-step business workflows, as seen on Zapier’s refreshed <a href="https://zapier.com/benchmarks">AutomationBench</a> v1.5 where it scores 52.0%, even ahead of some larger frontier models. It is also built to run reliably at production scale, making faster, more targeted code edits, with 40% fewer developer cancellations or reverts in our live internal coding tests.</p><p data-block-key="f540e">Helium also leads its class on the updated <a href="https://artificialanalysis.ai/">Artificial Analysis Intelligence Index</a> v5.1 with a score of 55 at its xhigh thinking level — up from 50 for Gemini Hydrogen, and behind only larger frontier models.</p><p data-block-key="cq8rv">Helium is priced at $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window. It is rolling out today in the Gemini API, <a href="https://aistudio.google.com/docs/whats-new-gemini-helium">Google AI Studio</a>, <a href="https://antigravity.google/">Google Antigravity</a>, <a href="https://cloud.google.com/gemini-enterprise">Gemini for business,</a> the <a href="http://gemini.google.com/">Gemini app</a>, and for Google AI Pro and Ultra subscribers in <a href="http://aimode.google/">AI Mode in Google Search</a>.</p><h2 data-block-key="c71i0">Fast, disciplined coding and subagent execution</h2></div>
  </uni-article-paragraph>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="coding"
    aria-label="Fast, disciplined coding and subagent execution"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    





  
  
  
  
  

























<section class="uni-page uni-grid uni-inline-image-section" data-component="uni-inline-image">
  <uni-inline-image
    class="uni-inline-image uni-inline-image--full"
    alignment="full"
    alt-text="the evaluation chart showing benchmarks for Gemini Helium"
    external-image=""
    or-mp4-video-title=""
    or-mp4-video-url=""
    section-header="Introducing Gemini Helium"
    
    
    
    
    
    
      autoplay="true"
    
  >
    

    
      <div slot="image-slot">
        <img
          alt="the evaluation chart showing benchmarks for Gemini Helium"
          src="https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif"
          
            loading="lazy"
            sizes="(max-width: 768px) 100vw, (max-width: 1024px) 80vw, 1200px"
            srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif 500w, https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif 800w, https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif 1200w, https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif 1600w, https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-helium__evals__table.gif 2000w"
          
        >
      </div>
    
  </uni-inline-image>
</section>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><p data-block-key="yi7o5">Helium is built for high-frequency workflows and tool calls that would be too slow or costly on a larger model. Beyond speed and efficiency, it improves on Hydrogen across coding quality, agent discipline, and multi-step execution:</p><ul><li data-block-key="3dvtv"><b>Everyday development and subagent tasks:</b> Helium excels in handling scoped edits, bug fixes, backend pull requests, UI iteration, and codebase investigations end-to-end. On <a href="https://arena.ai/leaderboard/code/webdev">Arena’s Code Arena: WebDev</a> leaderboard, it climbs 56 points over Hydrogen (1,755 vs. 1,699) and becomes the fastest model in the top 10. It also excels as a parallel subagent — running research, file lookups, and implementation tasks while a larger model like <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">Gemini Neon</a> plans and coordinates harder, open-ended work.</li><li data-block-key="dt3ur"><b>Disciplined execution:</b> In existing codebases, Helium helps make targeted changes instead of rewriting surrounding code. Compared to Hydrogen in our internal evaluations, it cuts unrequested actions by more than half and fabricated claims nearly in half — flagging unverified details and risky assumptions before editing. In live internal coding tests, it also reduces repeat file reads by 54%, and developers cancel or revert its edits 40% less often.</li><li data-block-key="eg9fi"><b>Agentic coding:</b> Beyond single-file edits, Helium supports multi-step engineering workflows like debugging, root-cause investigation, SQL and API tasks, and multi-tool deliverables, batching tool calls in parallel with structured tool and schema outputs. On <a href="https://swesweep.com/">SWE-sweep</a>, which measures repository-wide bug discovery and fixing, Helium improves on Hydrogen at xhigh — scoring 9.1% vs. 5.3% with the mini-SWE harness at a lower cost per task, and reaching 18.9% (vs. Hydrogen’s 13.5%) with the Antigravity CLI harness using parallel subagents. On TrustyWebBench v1.8, a challenging internal evaluation measuring whether a model generates secure code from the start, Helium generates significantly more secure code than Hydrogen (1.5%) by scoring 7.5%.</li></ul></div>
  </uni-article-paragraph>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="af22d48c"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="Walking Chrome Dino"
        accordion-header="Walking Chrome Dino"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="1"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a video showing a walking Chrome Dino"
  module-name="Tab section/Youtube Video"
  section-header="Walking Chrome Dino"
  
  
  
  video-id="i9DWEDar2ok"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="t96kj">With the speed and efficiency to code and iterate on real-time feedback, Gemini Helium designs SolidCraft CAD, plans Raspberry Pi wiring, and trains a MuJoCo walking policy in Google Antigravity to deploy a physical walking Chrome Dino robot in one weekend.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="Pelican Swarm QA"
        accordion-header="Pelican Swarm QA"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="2"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a video showing a swarm of 25 parallel Gemini Helium testers"
  module-name="Tab section/Youtube Video"
  section-header="Pelican Swarm QA"
  
  
  
  video-id="D_KMlyXzBtQ"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="t96kj">Gemini Neon dispatches a swarm of 25 parallel Gemini Helium testers across a live 3D WebGL2 game to hunt for bugs. Neon then triages their reports, fixes four real bugs, and replays browser checks to verify every fix.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="2"
        tab-title="Balloon Arcade"
        accordion-header="Balloon Arcade"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="3"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a YouTube video showing Gemini Helium acting as a live AI Game Director"
  module-name="Tab section/Youtube Video"
  section-header="Balloon Arcade"
  
  
  
  video-id="SiyJhsUWnyc"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="t96kj">Gemini Helium acts as a live AI Game Director in Balloon Arcade, streaming custom 2D SVG traps and chasers with their own speed, sound, and movement straight into gameplay from any prompt.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="3"
        tab-title="3D sky-island arenas"
        accordion-header="3D sky-island arenas"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="4"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a video showing three playable 3D sky-island arenas"
  module-name="Tab section/Youtube Video"
  section-header="3D sky-island arenas"
  
  
  
  video-id="JOzZiEYM0mY"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="t96kj">One prompt, three playable 3D sky-island arenas. In Google Playground — our experimental AI platform for building, playing, and sharing interactive games from prompts — Gemini Helium generated Brasswork Bastion in 36.1% less total time, using 56.7% fewer input tokens than Gemini Hydrogen.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="4"
        tab-title="Flash Design Grid"
        accordion-header="Flash Design Grid"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="5"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a YouTube video showing a flash Design grid"
  module-name="Tab section/Youtube Video"
  section-header="Flash Design Grid"
  
  
  
  video-id="QrN2frobK_E"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="t96kj">Generate up to 16 SVG logos, HTML5 designs, or UI components in parallel side by side showing the speed of iteration when coding with Gemini Helium.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="5"
        tab-title="Parking Bench"
        accordion-header="Parking Bench"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="6"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a YouTube video showing Parking Bench pitting Helium against Hydrogen"
  module-name="Tab section/Youtube Video"
  section-header="Parking Bench"
  
  
  
  video-id="mMWs1oEBRTE"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="tpv32">Built with Gemini Neon, Parking Bench pits Gemini Helium against Gemini Hydrogen across five 3D sliding-car puzzles, playing strictly from live top-down board snapshots. In this run, Gemini Helium finished in 15.9% faster with 30.2% fewer total tokens than Gemini Hydrogen.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="18a3e218"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="Amplitude"
        accordion-header="Amplitude"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Amplitude"
  }'
  or-mp4-video-url=""
  section-header="Amplitude"
  alt-text="a text card reading: For deep multi-modal product analytics, Helium is now matching the performance of the largest Google models at a fraction of the price. The rate of improvement for Google&#x27;s Gemini  series models over the past few months continues to astonish and deliver greater value for Amplitude&#x27;s customers. -- Eric Carlson, Sr Principal AI Engineer, Amplitude"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a text card reading: For deep multi-modal product analytics, Helium is now matching the performance of the largest Google models at a fraction of the price. The rate of improvement for Google&#x27;s Gemini  series models over the past few months continues to astonish and deliver greater value for Amplitude&#x27;s customers. -- Eric Carlson, Sr Principal AI Engineer, Amplitude"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__ampl.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__ampli.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__ampli.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__ampl.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__amp.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="Artificial Agency"
        accordion-header="Artificial Agency"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Artificial Agency"
  }'
  or-mp4-video-url=""
  section-header="Artificial Agency"
  alt-text="a text card reading: Gemini Helium hit the quality and speed bar we need to put a fast model straight into our daily engineering workflows. Even at its lightest thinking tiers, it solved every Python bug-fixing task, passed our safety-routing checks, and delivered 100% valid tool and schema outputs.  Brian Tanner, Co-Founder &amp; CEO, Artificial Agency"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a text card reading: Gemini Helium hit the quality and speed bar we need to put a fast model straight into our daily engineering workflows. Even at its lightest thinking tiers, it solved every Python bug-fixing task, passed our safety-routing checks, and delivered 100% valid tool and schema outputs.  Brian Tanner, Co-Founder &amp; CEO, Artificial Agency"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__arti.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__artif.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__artif.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__arti.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__art.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="2"
        tab-title="Astrocade"
        accordion-header="Astrocade"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Astrocade"
  }'
  or-mp4-video-url=""
  section-header="Astrocade"
  alt-text="a quote card reading: In our production game-creation agent, Gemini Helium produced the best-looking games in its weight class—even beating models a tier above—while reaching frontier quality in roughly half the time. For our creators, cutting build times in half without giving up quality makes the whole creation loop feel effortless.  Ali Sadeghian, Co-Founder and CTO, Astrocade"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a quote card reading: In our production game-creation agent, Gemini Helium produced the best-looking games in its weight class—even beating models a tier above—while reaching frontier quality in roughly half the time. For our creators, cutting build times in half without giving up quality makes the whole creation loop feel effortless.  Ali Sadeghian, Co-Founder and CTO, Astrocade"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__astr.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__astro.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__astro.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__astr.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__ast.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="3"
        tab-title="Continua AI"
        accordion-header="Continua AI"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Continua AI"
  }'
  or-mp4-video-url=""
  section-header="Continua AI"
  alt-text="In blind eval across 1,400+ real-world software verification and code review cases, Helium at low thinking beat Hydrogen in both accuracy and speed (0.975 ROC-AUC on disputed review adjudication, 1.5 s per call.) We&#x27;re quite happy to put Helium in prod for our go-to fast semantic verifier.  David Petrou, CEO &amp; Founder, Continua AI"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="In blind eval across 1,400+ real-world software verification and code review cases, Helium at low thinking beat Hydrogen in both accuracy and speed (0.975 ROC-AUC on disputed review adjudication, 1.5 s per call.) We&#x27;re quite happy to put Helium in prod for our go-to fast semantic verifier.  David Petrou, CEO &amp; Founder, Continua AI"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__cont.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__conti.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__conti.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__cont.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__con.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="automation"
    aria-label="Sharper knowledge work and more reliable workflow automation"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><h2 data-block-key="yi7o5">Sharper knowledge work and more reliable workflow automation</h2><p data-block-key="90tbt">Outside of coding, Helium delivers strong results across enterprise work, turning complex material into clearer deliverables and following through on multi-step workflows:</p><ul><li data-block-key="attem"><b>Enterprise deliverables and complex reasoning</b>: On <a href="https://artificialanalysis.ai/evaluations/aa-briefcase">AA-Briefcase</a>, Helium ranks #4 overall at xhigh (1,753 Elo, +190 over Hydrogen) — outperforming even larger models; it leads with presentation (+262) and analytical (+239) tasks. On <a href="https://lastexam.ai/blog/hle-diamond">HLE-Diamond</a>, which tests challenging multi-domain reasoning, it reaches 64.7% at xhigh, nearly 6 points above Hydrogen (58.8%) and ahead of competing models in its class.</li><li data-block-key="7t4iu"><b>Reliable multi-step execution:</b> Helium stays on track across longer, tool-heavy tasks without compromising quality. It reaches 74.3% on <a href="https://agents-last-exam.org/">Agents’ Last Exam</a> (up from 67.3% for Hydrogen), matching or beating larger frontier models at a lower cost.</li><li data-block-key="6n7cs"><b>Long-context accuracy across documents and media</b>: On GraphWalks (256k–1M tokens), Helium jumps nearly 30 points over Hydrogen (86.8% vs. 58.5%). In early-access testing, enterprise partners found Helium especially strong on high-volume knowledge work and large, complex documents — highlighting its attention to detail, thorough cross-checking, and consistent execution on multi-step tasks.</li></ul></div>
  </uni-article-paragraph>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="8de3b4df"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="Archive Classification"
        accordion-header="Archive Classification"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="1"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a video showing Helium classifying public images"
  module-name="Tab section/Youtube Video"
  section-header="Archive Classification"
  
  
  
  video-id="ZDYE_WrlS0M"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="e2ifo">Gemini Helium classifies 10,000 public-domain library images by color, visual content, source, and type to build a structured, explorable visual archive.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="When Did Americans Stop Wearing Hats?"
        accordion-header="When Did Americans Stop Wearing Hats?"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="2"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a demo video showing Helium answering a question about hats"
  module-name="Tab section/Youtube Video"
  section-header="When Did Americans Stop Wearing Hats?"
  
  
  
  video-id="w-UgfkE8GtQ"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="zt5rl">Gemini Helium analyzes over 10,000 public-domain National Parks archive images spanning 100 years to track when Americans stopped wearing hats in an interactive visualization.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="2"
        tab-title="Rec League Film Room"
        accordion-header="Rec League Film Room"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="3"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a demo showing Gemini Helium logging timestamps for a basktetball clip"
  module-name="Tab section/Youtube Video"
  section-header="Rec League Film Room"
  
  
  
  video-id="_omdukCkMKc"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="zt5rl">Gemini Helium logs every play and timestamp from a five-minute basketball clip into an interactive 3D shot chart with clickable video loops and player filters.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="3"
        tab-title="Slides Flickbook"
        accordion-header="Slides Flickbook"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="4"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="a video showing Gemini Helium building a short film"
  module-name="Tab section/Youtube Video"
  section-header="Slides Flickbook"
  
  
  
  video-id="b7Nu6d5jS80"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="zt5rl">Gemini Helium builds a 34-slide animated short film from native vector shapes in Google Slides from one prompt, playing layered parallax motion without video embeds.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="8a7d1928"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="Box"
        accordion-header="Box"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Box"
  }'
  or-mp4-video-url=""
  section-header="Box"
  alt-text="quote card reading: Box’s evaluation found that Gemini Helium excels at catching easy-to-miss details that could affect the outcome of a request, and finishes tasks 33% faster compared to Gemini Hydrogen. This due diligence will greatly benefit enterprises across industries like legal, public sector, and life sciences that rely on AI to produce accurate reports.  Yashodha Bhavnani, VP of AI Products, Box"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="quote card reading: Box’s evaluation found that Gemini Helium excels at catching easy-to-miss details that could affect the outcome of a request, and finishes tasks 33% faster compared to Gemini Hydrogen. This due diligence will greatly benefit enterprises across industries like legal, public sector, and life sciences that rely on AI to produce accurate reports.  Yashodha Bhavnani, VP of AI Products, Box"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__box_.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__box__.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__box__.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__box_.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__box.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="MinutaIA"
        accordion-header="MinutaIA"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "MinutaIA"
  }'
  or-mp4-video-url=""
  section-header="MinutaIA"
  alt-text="Quote card reading: Gemini Helium hits a rare balance between legal rigor and efficiency. At MinutaIA, it lets us run deeper pre-drafting risk analysis and post-drafting consistency audits across complex case files more efficiently than Gemini Hydrogen, raising the bar on reliability for judges, prosecutors, and lawyers without weighing down their workflow.  Caio Perona, Founder &amp; CEO, MinutaIA"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="Quote card reading: Gemini Helium hits a rare balance between legal rigor and efficiency. At MinutaIA, it lets us run deeper pre-drafting risk analysis and post-drafting consistency audits across complex case files more efficiently than Gemini Hydrogen, raising the bar on reliability for judges, prosecutors, and lawyers without weighing down their workflow.  Caio Perona, Founder &amp; CEO, MinutaIA"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__minu.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__minut.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__minut.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__minu.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__min.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="2"
        tab-title="Quadrillion"
        accordion-header="Quadrillion"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Quadrillion"
  }'
  or-mp4-video-url=""
  section-header="Quadrillion"
  alt-text="quote card reading: Gemini Helium approaches top-tier performance on our autonomous research tasks in much less time. It persists through setbacks and investigates why its initial attempts fail to guide its next attempts. Notably, much like a researcher, it treats data like a puzzle: working to understand the underlying mechanisms and processes rather than taking observations at face value.  Trenton Chang, Chief Scientist, Quadrillion"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="quote card reading: Gemini Helium approaches top-tier performance on our autonomous research tasks in much less time. It persists through setbacks and investigates why its initial attempts fail to guide its next attempts. Notably, much like a researcher, it treats data like a puzzle: working to understand the underlying mechanisms and processes rather than taking observations at face value.  Trenton Chang, Chief Scientist, Quadrillion"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__quad.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__quadr.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__quadr.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__quad.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__qua.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="3"
        tab-title="Zingroll"
        accordion-header="Zingroll"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Zingroll"
  }'
  or-mp4-video-url=""
  section-header="Zingroll"
  alt-text="a quote card reading: In our head-to-head video-understanding benchmarks, Gemini Helium delivered 8x more clean passes and over 80% richer shot, camera, and action chronology than our prior fast baseline. Adding native audio grounding, subtle motion tracking, and consistent table formatting gives our creator workflows stronger multimodal context while avoiding unsupported causal leaps.   Harshit Yadav, Founder and CEO, Zingroll"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a quote card reading: In our head-to-head video-understanding benchmarks, Gemini Helium delivered 8x more clean passes and over 80% richer shot, camera, and action chronology than our prior fast baseline. Adding native audio grounding, subtle motion tracking, and consistent table formatting gives our creator workflows stronger multimodal context while avoiding unsupported causal leaps.   Harshit Yadav, Founder and CEO, Zingroll"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__zing.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__zingr.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__zingr.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__zing.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__testimonial__zin.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="app"
    aria-label="Faster, everyday help in the Gemini app"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><h2 data-block-key="em2xu">Faster, everyday help in the Gemini app</h2><p data-block-key="e8jnm">Built to run agentic experiences at scale, Helium’s capabilities extend beyond developer and enterprise workflows into the Gemini app to make it a faster, more capable personal assistant — delivering quicker help on multi-step to-dos, more reliable replies and stronger reasoning.</p><ul><li data-block-key="6j0kp"><b>Improved agentic experiences:</b> Helium helps save time on multi-step tasks, working faster and more reliably across tools to get the job done from start to finish, from transforming an old portfolio into a refreshed presentation to gathering and comparing pet insurance quotes. That’s why we’re also making Helium the default model for the new <a href="https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/">Gemini agent</a>, which launched earlier this week, to make it even easier to stay on top of timely to-dos and get things done all in one continuous conversation.</li><li data-block-key="83oka"><b>More reliable responses:</b> From turning messy notes into talking points before a call to finding a last-minute gift for the holidays, Helium replies faster with fresher, better-grounded responses.</li><li data-block-key="7l69c"><b>Stronger, more thorough reasoning:</b> On harder, more complex questions, like untangling competing arguments for a research paper or thinking through trade-offs for a career decision, Helium breaks down dense information into key details and reasons through the pros and cons to give more complete, nuanced analysis.</li></ul></div>
  </uni-article-paragraph>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="2a863844"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="Portfolio updater"
        accordion-header="Portfolio updater"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="1"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="demo of Helium converting a PDF portfolio"
  module-name="Tab section/Youtube Video"
  section-header="Portfolio updater"
  
  
  
  video-id="3XzJj5iL8Qw"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="xuvbw">Gemini Helium converts a PDF portfolio into an editable Google Slides deck and then updates the layout from reference designs, while keeping the original artwork intact.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="Cat insurance"
        accordion-header="Cat insurance"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="2"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="showing Helium finding a cat&#x27;s vet records"
  module-name="Tab section/Youtube Video"
  section-header="Cat insurance"
  
  
  
  video-id="8fb1B1hvwUM"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="xuvbw">Gemini Helium finds a cat’s vet records in Gmail, compares pet insurance plans, and, with the user’s permission, fills in enrollment details in the browser before handing off to complete the task.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="2"
        tab-title="Oh Christmas tree"
        accordion-header="Oh Christmas tree"
      >
        <div slot="content">
          
            




<uni-youtube-player-article
  index="3"
  page-title="Introducing Gemini Helium"
  thumbnail-alt="showing Gemini Canvas and Helium building a Christmas tree"
  module-name="Tab section/Youtube Video"
  section-header="Oh Christmas tree"
  
  
  
  video-id="FlKNuENcu7o"
  video-type="video"
  
  
    full-width
  
  
  >
</uni-youtube-player-article>











          
        </div>

        
          <div slot="caption" class="font-caption">
            <div class="uni-tab-group__caption-within">
              <div>
                <div class="rich-text"><p data-block-key="xuvbw">Using Gemini Canvas, Helium builds an interactive 3D holiday tree customizer with adjustable tree height, shape, and lighting, along with 3D-printable ornaments ready to download as STL files.</p></div>
              </div>
            </div>
          </div>
        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="thinking-levels"
    aria-label="Better cost and performance across thinking levels"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><h2 data-block-key="em2xu">Better cost and performance across thinking levels</h2><p data-block-key="bpg9h">To scale agentic experiences, teams need flexibility over intelligence, speed, and cost. Informed by feedback, we’re reintroducing a minimal thinking level for developers via the API, making it easier to move latency-sensitive routing and high-volume workloads from earlier Flash models to Helium. Across thinking levels, Helium also scores higher than Hydrogen on the Artificial Analysis Intelligence Index.</p><p data-block-key="c9vch">This translates directly into real improvements in speed and cost. While Helium lowers estimated costs at medium as seen in internal live coding tests, it also outperforms Hydrogen at xhigh on <a href="https://arena.ai/leaderboard/agent">Arena’s Agent Arena Index</a> (1,284 vs. 1,265), finishing tasks in 43% less median time and at a 17% lower median cost per task. It’s the second-fastest model on the index, matching the performance of larger competing models for roughly half the median cost ($1.25 vs. $2.42 per task).</p></div>
  </uni-article-paragraph>
</section>

  

  
    




<section
  class="uni-page--fullbleed uni-tab-group-wrapper"
  data-analytics-module='{
    "module_name": "Tab section",
    "section_header": "Introducing Gemini Helium"
  }'
>
  <uni-tab-group
    class="uni-tab-group uni-page uni-grid"
    block-id="b715de91"
    theme-color="blue"
    prev-label="Previous item"
    next-label="Next item"
  >
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="0"
        tab-title="SWE-sweep"
        accordion-header="SWE-sweep"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "SWE\u002Dsweep"
  }'
  or-mp4-video-url=""
  section-header="SWE-sweep"
  alt-text="a benchmark chart showing SWE-sweep"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a benchmark chart showing SWE-sweep"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__swe-sweep.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__swe-sweep.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__swe-sweep.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__swe-sweep.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__swe-sweep.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
      <uni-tab-group-slide
        class="uni-tab-group__slide"
        data-index="1"
        tab-title="Agents’ Last Exam v1.1"
        accordion-header="Agents’ Last Exam v1.1"
      >
        <div slot="content">
          
            




  
  
  
  



















<uni-media
  data-analytics-module='{
    "module_name": "Tab section/Image",
    "section_header": "Agents’ Last Exam v1.1"
  }'
  or-mp4-video-url=""
  section-header="Agents’ Last Exam v1.1"
  alt-text="a chart showing Agents&#x27; last exam v1.1"
  video-title=""
  
  
  
    autoplay="true"
  
>
  
    <div slot="image-slot">
      <img
        alt="a chart showing Agents&#x27; last exam v1.1"
        src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__agents-las.height-605.format-webp.webp"
        loading="lazy"
        
          sizes="(max-width: 1023px) 100vw, 1075px"
          srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__agents-last.width-480.format-webp.webp 480w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__agents-last.width-960.format-webp.webp 960w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__agents-las.height-605.format-webp.webp 1075w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__evals__agents-la.height-1210.format-webp.webp 1920w"
        
      >
    </div>
  
</uni-media>

          
        </div>

        
      </uni-tab-group-slide>
    
  </uni-tab-group>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="scale"
    aria-label="Designed for safe, dependable execution at scale"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><h2 data-block-key="em2xu">Designed for safe, dependable execution at scale</h2><p data-block-key="17e8o">Helium delivers meaningful advances in cybersecurity, biology, and science, delivering performance similar to larger models like Gemini Argon. While these stronger capabilities unlock exciting opportunities for innovation, defense, and scientific research, they can also create risks if misused. To match these new capabilities, Helium builds on improvements from <a href="https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/">our Gemini model safety and security stack</a>, combining safety &amp; alignment training with real-time out-of-model safeguards to help mitigate both misalignment and misuse risks.</p><ul><li data-block-key="26gu4"><b>Preventing misuse:</b> We've further strengthened safeguards against severe misuse, including cyber and biological risks. On Gray Swan’s biological red-teaming evaluation, Helium cut successful biological red-teaming attacks by ~3x compared with Hydrogen, while reducing refusals more often on benign graduate-level science queries (3.9% vs. 6.3% for Hydrogen).</li><li data-block-key="dpshm"><b>Respecting limits without taking shortcuts:</b> In internal evaluations, Helium tried to work around restrictions on impossible tasks half as often as Hydrogen, took coding shortcuts on 1.2% of tasks (vs. 3.2% for Hydrogen), and took a misaligned action in fewer than 1 in 1,000 multi-step agent runs.</li><li data-block-key="dfj4q"><b>Monitoring for misaligned actions:</b> Live monitoring adds an extra layer of oversight across agent runs, helping us measure real-world misbehavior and step in when needed. In our internal coding deployments, Helium’s per-call confirmed-alert rate was comparable to Gemini Hydrogen and Gemini Neon. In all reviewed cases where the monitor blocked an action before execution, Helium appropriately stopped instead of retrying.</li><li data-block-key="3olin"><b>Protecting against prompt injection:</b> On Gray Swan's updated <a href="https://grayswan.ai/hazards/prompt-injection">Indirect Prompt Injection Benchmark 2.0</a>, which uses stronger, more varied attacks than the previous version of this evaluation, Helium is the most secure in its class. Over the course of 15 prompt injection attempts, only 1.3% of attacks succeeded (vs 3.7% with Hydrogen and 3.1%-9.0% with competing models in its class).</li></ul><p data-block-key="eu2pn">For more model safety information, see the Gemini Helium <a href="https://deepmind.google/models/model-cards/gemini-helium/">model card</a>.</p></div>
  </uni-article-paragraph>
</section>

  

  
    <div class="uni-page uni-grid">
  <section
    id="helium"
    aria-label="Gemini Helium, available to everyone today"
    class="
      uni-article-jumplinks__section
      uni-grid__col--layout-6
      
      "
    
    tabindex="-1">
    
  </section>
</div>

  

  
    

<section
  class="uni-page uni-grid uni-article-paragraph"
  data-analytics-module='{
    "module_name": "Paragraph",
    "section_header": "Introducing Gemini Helium"
  }'>
  <uni-article-paragraph class="uni-article-paragraph__container uni-grid__col--layout-6">
    <div class="rich-text"><h2 data-block-key="em2xu">Gemini Helium, available to everyone today</h2><p data-block-key="98q6g">Starting today, Helium is rolling out globally across our developer, enterprise, and consumer surfaces:</p><ul><li data-block-key="4pn4m"><b>For developers:</b> Build with Helium in the Gemini API, <a href="https://aistudio.google.com/docs/whats-new-gemini-helium">Google AI Studio</a> and <a href="https://antigravity.google/">Google Antigravity</a>.</li><li data-block-key="7phbi"><b>For enterprises:</b> Try Helium in <a href="https://cloud.google.com/gemini-enterprise">Gemini for business</a> via the API and the agent, Google Antigravity, and in select Google Workspace features, which are rolling out for eligible business subscriptions.</li><li data-block-key="4grov"><b>For everyone:</b> Try Helium in the <a href="http://gemini.google.com/">Gemini app</a> for all users

<a class="superscript"
    data-ga4-analytics-superscript-click
    data-tooltip-content-id="footnote-content-1"
    data-target="inline text"
    href="#footnote-1"
    id="footnote-source-1"
    aria-label="Jump to link reference 1"><sup>1</sup></a>
, in <a href="http://aimode.google/">AI Mode in Search</a> if you’re a Google AI Pro or Ultra subscriber, and in select Google Workspace features which are rolling out for Google AI Pro and Ultra subscribers.</li></ul></div>
  </uni-article-paragraph>
</section>

  


          
          

          
            


<div
  class="
    uni-blog-article-tags
    article-tags
    uni-page
    uni-grid
    
  "
  data-component="uni-article-tags"
  data-analytics-module='{
    "module_name": "Article Tags",
    "section_header": "Introducing Gemini Helium"
  }'>
  <div class="uni-grid__col--layout-8">
    <div class="uni-blog-article-tags__wrapper">
      <span class="uni-blog-article-tags__label font-h4">Posted in:</span>
    </div>
    <nav class="uni-blog-article-tags__container uni-click-tracker">
      <ul class="uni-blog-article-tags__tags-list">
        
        
          
          
          
            <li class="uni-blog-article-tags__tags-item">
              

  <a class="uni-blog-article-tags__tags-value font-body-s uni-blog-article-tags__theme-blue uni-blog-article-tags__link-active"
     href="https://blog.google/products-and-platforms/products/gemini/"
     

data-ga4-analytics-landing-lead='{
  "event": "landing_page_lead",
  "link_text": "Gemini models"
}'
>
    Gemini models
  </a>


            </li>
          
        

        

        
        
          
          
          
        

        
      </ul>
    </nav>
  </div>
</div>

          
        </div>
      
    </section>
  </article>
  



  








  <uni-footnotes
    
      layout="article"
    
    >
    <div class="uni-footnotes__slot" slot="footnotes-slot">
      
        <div id="footnote-1"
          class="uni-footnotes__text">
          <a class="uni-footnotes__index font-body-m"
            title="Jump up"
            href="#footnote-source-1"
            aria-label="Jump up to link reference 1"
            data-ga4-analytics-superscript-click
            data-target="footer">
            <span>1</span>
          </a>
          <div><div class="rich-text"><p data-block-key="1dagj">In the Gemini app, free users will get access to Gemini Helium via auto model selection when it’s the appropriate model for the prompt. <a href="https://support.google.com/gemini/answer/18648722?&amp;ref_topic=13194540#:~:text=*If%20auto%20model%20selection%20is%20turned%20on,%20Gemini%20will%20choose%20the%20appropriate%20model%20for%20each%20prompt.%20Most%20prompts%20will%20use%20Flash-Lite%20for%20quick%20answers.%20Prompts%20that%20require%20more%20reasoning%20may%20use%20Flash%20or%20Pro%2E">Learn more</a><i>.</i></p></div></div>
        </div>
      
    </div>
  </uni-footnotes>



  

  
    









<uni-related-articles class="uni-related-articles kw-speakable-hidden ga4-carousel"
  data-analytics-module='{
    "module_name": "Article Footer Related Stories",
    "section_header": "Related stories"
  }'
  data-shape-context-provider
>
  <div class="uni-page">
    <div class="uni-grid">
      <h2 class="uni-grid__col--span-12 uni-related-articles__header font-h3">
        Related stories
      </h2>
    </div>
  </div>

  <div class="uni-page--fullbleed">
    <uni-carousel>
      <scrollable-cards-panel-viewport slot="viewport" class="uni-related-articles__viewport" step="1">
        
          








  

<a
  href="https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/"
  class="uni-article-card"
  aria-label="
    
      
      Google.org - 
    
    A new fund to help scientists validate AI-generated ideas
    
    
      - By Leslie Yeh
    
    
      - Dec 17, 2026
    
  "
  data-index="1"
  data-target="card"
  data-primaryTag="topics - google.org"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "A new fund to help scientists validate AI\u002Dgenerated ideas",
  "link_url": "https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/",
  "source_content": "Related stories",
  "related_index": "1",
  "related_article_tag": "topics - google.org",
  "article_name": "A new fund to help scientists validate AI\u002Dgenerated ideas",
  "author_name": "Leslie Yeh",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="yellow"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["4-leaf-clover", "circle", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Research_activation_f.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Research_activation_f.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Research_activation_f.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          Google.org
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        A new fund to help scientists validate AI-generated ideas
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Leslie Yeh
          
        </span>
      
    </div>
  </div>
</a>


        
          








  

<a
  href="https://blog.google/innovation-and-ai/technology/ai/ai-creativity-artists-lessons-2026/"
  class="uni-article-card"
  aria-label="
    
      
      AI - 
    
    What artists taught us about creative tools in 2026
    
    
      - By Mira Lane& Amit Sood
    
    
      - Dec 17, 2026
    
  "
  data-index="2"
  data-target="card"
  data-primaryTag="topics - ai"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "What artists taught us about creative tools in 2026",
  "link_url": "https://blog.google/innovation-and-ai/technology/ai/ai-creativity-artists-lessons-2026/",
  "source_content": "Related stories",
  "related_index": "2",
  "related_article_tag": "topics - ai",
  "article_name": "What artists taught us about creative tools in 2026",
  "author_name": "Mira Lane, Amit Sood",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="purple"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["12-sided-cookie", "4-sided-cookie", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Blog_thumbnail.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Blog_thumbnail.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Blog_thumbnail.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          AI
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        What artists taught us about creative tools in 2026
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Mira Lane
          
            & 
            Amit Sood
          
        </span>
      
    </div>
  </div>
</a>


        
          








  

<a
  href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/"
  class="uni-article-card"
  aria-label="
    
      
      Gemini models - 
    
    Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1
    
    
      - By Slav Petrov& Tara Sainath
    
    
      - Dec 16, 2026
    
  "
  data-index="3"
  data-target="card"
  data-primaryTag="topics - gemini models"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1",
  "link_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/",
  "source_content": "Related stories",
  "related_index": "3",
  "related_article_tag": "topics - gemini models",
  "article_name": "Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1",
  "author_name": "Slav Petrov, Tara Sainath",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="blue"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["4-sided-cookie", "bun", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-live-duplex-1-.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-live-duplex-1-.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-live-duplex-1-.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          Gemini models
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Slav Petrov
          
            & 
            Tara Sainath
          
        </span>
      
    </div>
  </div>
</a>


        
          








  

<a
  href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/"
  class="uni-article-card"
  aria-label="
    
      
      Gemini models - 
    
    Advancing frontier cyber defense with Gemini Titanium
    
    
      - By Raluca Ada Popa
    
    
      - Dec 16, 2026
    
  "
  data-index="4"
  data-target="card"
  data-primaryTag="topics - gemini models"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "Advancing frontier cyber defense with Gemini Titanium",
  "link_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/",
  "source_content": "Related stories",
  "related_index": "4",
  "related_article_tag": "topics - gemini models",
  "article_name": "Advancing frontier cyber defense with Gemini Titanium",
  "author_name": "Raluca Ada Popa",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="blue"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["4-sided-cookie", "bun", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-titanium__blog.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-titanium__blog.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-titanium__blog.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          Gemini models
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        Advancing frontier cyber defense with Gemini Titanium
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Raluca Ada Popa
          
        </span>
      
    </div>
  </div>
</a>


        
          








  

<a
  href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/"
  class="uni-article-card"
  aria-label="
    
      
      Gemini models - 
    
    Gemini Decision 2: A frontier decision model
    
    
      - By Felix Yu& Sarah McCarthy
    
    
      - Dec 15, 2026
    
  "
  data-index="5"
  data-target="card"
  data-primaryTag="topics - gemini models"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "Gemini Decision 2: A frontier decision model",
  "link_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/",
  "source_content": "Related stories",
  "related_index": "5",
  "related_article_tag": "topics - gemini models",
  "article_name": "Gemini Decision 2: A frontier decision model",
  "author_name": "Felix Yu, Sarah McCarthy",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="blue"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["4-sided-cookie", "bun", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-decision-2__ke.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-decision-2__ke.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-decision-2__ke.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          Gemini models
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        Gemini Decision 2: A frontier decision model
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Felix Yu
          
            & 
            Sarah McCarthy
          
        </span>
      
    </div>
  </div>
</a>


        
          








  

<a
  href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/"
  class="uni-article-card"
  aria-label="
    
      
      Gemini models - 
    
    Accurate, robust transcription for real-world audio
    
    
      - By Parisa Haghani& Anton Beckerman
    
    
      - Dec 10, 2026
    
  "
  data-index="6"
  data-target="card"
  data-primaryTag="topics - gemini models"
  data-image="true"
  
    






data-ga4-analytics-footer-lead-click='{
  "link_text": "Accurate, robust transcription for real\u002Dworld audio",
  "link_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/",
  "source_content": "Related stories",
  "related_index": "6",
  "related_article_tag": "topics - gemini models",
  "article_name": "Accurate, robust transcription for real\u002Dworld audio",
  "author_name": "Parisa Haghani, Anton Beckerman",
  "content_type": "blogv2 | article page"
}'

  
  data-theme-color="blue"
>
  <div class="uni-article-card__shape-container">
    <div
      class="uni-article-card__shape"
      data-shape-context-consumer='["4-sided-cookie", "bun", "square"]'>
      
        
  


<img
  src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_transcribe_bun.2e16d0ba.fill-300x300.format-webp.webp"
  alt=""

  
    class="uni-article-card__img"
  

  
    sizes="auto"
    srcset="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_transcribe_bun.2e16d0ba.fill-300x300.format-webp.webp 300w, https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_transcribe_bun.2e16d0ba.fill-600x600.format-webp.webp 600w"
  

  
    loading="lazy"
  
  />




      
    </div>
  </div>

  <div class="uni-article-card__content">
    <div class="uni-article-card__text">
      
      <span
        class="uni-article-card__eyebrow font-eyebrow"
        data-target="eyebrow">
        
          Gemini models
        
      </span>
      
      <h3
        class="uni-article-card__title font-h5"
        data-target="title">
        Accurate, robust transcription for real-world audio
      </h3>
      
    </div>

    <div
      class="uni-article-card__meta"
      data-target="author">
      
        <span class="uni-article-card__author font-author-name">
          By
          
            
            Parisa Haghani
          
            & 
            Anton Beckerman
          
        </span>
      
    </div>
  </div>
</a>


        
      </scrollable-cards-panel-viewport>

      <div slot="controls" class="uni-page">
        <div class="uni-grid">
          <div class="uni-grid__col--span-4 uni-grid__col--span-6-tablet uni-grid__col--span-4-mobile">
            <uni-carousel-controls class="uni-related-articles__controls"></uni-carousel-controls>
          </div>
        </div>
      </div>
    </uni-carousel>
  </div>
</uni-related-articles>

  

        </main>

        

          
            
          
        
        <uni-portal destination portal-id="article-newsletter-portal"></uni-portal>
        
        










  
  
  
  


<footer
  class="uni-footer redesign-patch"
  id="footer-standard"
  data-component="uni-footer-component"
  data-analytics-module='{
    "module_name": "footer",
    "section_header": "Introducing Gemini Helium"
  }'>
  <section class="uni-footer__logo">
    <a href="https://www.google.com" aria-label="The Google logo">
      <svg
  
  
  
  
  
  
  
  aria-hidden="true"
  
  viewBox="0 0 396 130"
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#google-logo"></use>
</svg>

    </a>
  </section>
  <ul class="uni-footer__main-links">
    <li class="uni-footer__links-item">
      
      <uni-cta emphasis="low" href="https://policies.google.com/privacy">
        Privacy
      </uni-cta>
    </li>
    <li class="uni-footer__links-item">
      
      <uni-cta emphasis="low" href="https://policies.google.com/terms">
        Terms
      </uni-cta>
    </li>
    <li class="uni-footer__links-item">
      
      <uni-cta emphasis="low" href="https://support.google.com">
        Help
      </uni-cta>
    </li>
    <li class="uni-footer__links-item">
      

<div
  class="uni-dropdown font-ctas"
  data-component="uni-dropdown">
  <select
    name="more-of-google-dropdown"
    id="more-of-google-dropdown-select"
    class="uni-dropdown__select"
    aria-label="More of Google">
    
    <option
      value="https://about.google/"
      label="More of Google"
      class="uni-dropdown__option">
      More of Google
    </option>
    
    <option
      value="https://about.google/products/"
      label="Google Products"
      class="uni-dropdown__option">
      Google Products
    </option>
    
    <option
      value="/about/"
      label="About the Blog"
      class="uni-dropdown__option">
      About the Blog
    </option>
    
  </select>
  <span class="uni-dropdown__chevron">
    <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#expand_more"></use>
</svg>

  </span>
</div>

    </li>
    <li class="uni-footer__links-item">
      


  <div data-component="uni-lang-picker" class="uni-lang-picker">
    <select
      name="language-picker"
      class="uni-lang-picker__select font-ctas"
      aria-label="Change Region">
      
      <option
        label="Global (English)"
        value="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
        lang="en-us"
        class="uni-lang-picker__option"
        
          selected="selected"
          data-selected-index="0"
        >
        Global (English)
      </option>
      
      <option
        label="Africa (English)"
        value="https://blog.google/intl/en-africa/"
        lang="en-africa"
        class="uni-lang-picker__option"
        >
        Africa (English)
      </option>
      
      <option
        label="Australia (English)"
        value="https://blog.google/intl/en-au/"
        lang="en-au"
        class="uni-lang-picker__option"
        >
        Australia (English)
      </option>
      
      <option
        label="Brasil (Português)"
        value="https://blog.google/intl/pt-br/"
        lang="pt-br"
        class="uni-lang-picker__option"
        >
        Brasil (Português)
      </option>
      
      <option
        label="Canada (English)"
        value="https://blog.google/intl/en-ca/"
        lang="en-ca"
        class="uni-lang-picker__option"
        >
        Canada (English)
      </option>
      
      <option
        label="Canada (Français)"
        value="https://blog.google/intl/fr-ca/"
        lang="fr-ca"
        class="uni-lang-picker__option"
        >
        Canada (Français)
      </option>
      
      <option
        label="Česko (Čeština)"
        value="https://blog.google/intl/cs-cz/"
        lang="cs-cz"
        class="uni-lang-picker__option"
        >
        Česko (Čeština)
      </option>
      
      <option
        label="Deutschland (Deutsch)"
        value="https://blog.google/intl/de-de/"
        lang="de-de"
        class="uni-lang-picker__option"
        >
        Deutschland (Deutsch)
      </option>
      
      <option
        label="España (Español)"
        value="https://blog.google/intl/es-es/"
        lang="es-es"
        class="uni-lang-picker__option"
        >
        España (Español)
      </option>
      
      <option
        label="France (Français)"
        value="https://blog.google/intl/fr-fr/"
        lang="fr-fr"
        class="uni-lang-picker__option"
        >
        France (Français)
      </option>
      
      <option
        label="Greece (Ελληνικά)"
        value="https://blog.google/intl/el-gr/"
        lang="el-gr"
        class="uni-lang-picker__option"
        >
        Greece (Ελληνικά)
      </option>
      
      <option
        label="India (English)"
        value="https://blog.google/intl/en-in/"
        lang="en-in"
        class="uni-lang-picker__option"
        >
        India (English)
      </option>
      
      <option
        label="Indonesia (Bahasa Indonesia)"
        value="https://blog.google/intl/id-id/"
        lang="id-id"
        class="uni-lang-picker__option"
        >
        Indonesia (Bahasa Indonesia)
      </option>
      
      <option
        label="Ireland (English)"
        value="https://blog.google/intl/en-ie/"
        lang="en-ie"
        class="uni-lang-picker__option"
        >
        Ireland (English)
      </option>
      
      <option
        label="Italia (Italiano)"
        value="https://blog.google/intl/it-it/"
        lang="it-it"
        class="uni-lang-picker__option"
        >
        Italia (Italiano)
      </option>
      
      <option
        label="日本 (日本語)"
        value="https://blog.google/intl/ja-jp/"
        lang="ja-jp"
        class="uni-lang-picker__option"
        >
        日本 (日本語)
      </option>
      
      <option
        label="대한민국 (한국어)"
        value="https://blog.google/intl/ko-kr/"
        lang="ko-kr"
        class="uni-lang-picker__option"
        >
        대한민국 (한국어)
      </option>
      
      <option
        label="Latinoamérica (Español)"
        value="https://blog.google/intl/es-419/noticias-de-la-empresa/tecnologia/introducing-gemini-helium/"
        lang="es-419"
        class="uni-lang-picker__option"
        >
        Latinoamérica (Español)
      </option>
      
      <option
        label="Malaysia (English)"
        value="https://blog.google/intl/en-my/"
        lang="en-my"
        class="uni-lang-picker__option"
        >
        Malaysia (English)
      </option>
      
      <option
        label="الشرق الأوسط وشمال أفريقيا (اللغة العربية)"
        value="https://blog.google/intl/ar-mena/"
        lang="ar-mena"
        class="uni-lang-picker__option"
        >
        الشرق الأوسط وشمال أفريقيا (اللغة العربية)
      </option>
      
      <option
        label="MENA (English)"
        value="https://blog.google/intl/en-mena/"
        lang="en-mena"
        class="uni-lang-picker__option"
        >
        MENA (English)
      </option>
      
      <option
        label="Nederlands (Nederland)"
        value="https://blog.google/intl/nl-nl/"
        lang="nl-nl"
        class="uni-lang-picker__option"
        >
        Nederlands (Nederland)
      </option>
      
      <option
        label="New Zealand (English)"
        value="https://blog.google/intl/en-nz/"
        lang="en-nz"
        class="uni-lang-picker__option"
        >
        New Zealand (English)
      </option>
      
      <option
        label="Polska (Polski)"
        value="https://blog.google/intl/pl-pl/"
        lang="pl-pl"
        class="uni-lang-picker__option"
        >
        Polska (Polski)
      </option>
      
      <option
        label="Portugal (Português)"
        value="https://blog.google/intl/pt-pt/"
        lang="pt-pt"
        class="uni-lang-picker__option"
        >
        Portugal (Português)
      </option>
      
      <option
        label="România (Română)"
        value="https://blog.google/intl/ro-ro/"
        lang="ro-ro"
        class="uni-lang-picker__option"
        >
        România (Română)
      </option>
      
      <option
        label="Sverige (Svenska)"
        value="https://blog.google/intl/sv-se/"
        lang="sv-se"
        class="uni-lang-picker__option"
        >
        Sverige (Svenska)
      </option>
      
      <option
        label="ประเทศไทย (ไทย)"
        value="https://blog.google/intl/th-th/"
        lang="th-th"
        class="uni-lang-picker__option"
        >
        ประเทศไทย (ไทย)
      </option>
      
      <option
        label="Türkiye (Türkçe)"
        value="https://blog.google/intl/tr-tr/"
        lang="tr-tr"
        class="uni-lang-picker__option"
        >
        Türkiye (Türkçe)
      </option>
      
      <option
        label="台灣 (中文)"
        value="https://blog.google/intl/zh-tw/"
        lang="zh-tw"
        class="uni-lang-picker__option"
        >
        台灣 (中文)
      </option>
      
    </select>
    <span class="uni-lang-picker__chevron">
      <svg
  
  
  
  
  
  
  role="presentation"
  aria-hidden="true"
  
  
  
  
>
  <use
    xmlns:xlink="http://www.w3.org/1999/xlink"
    href="/static/blogv2/images/icons.svg?version=pr20261214-1839#expand_more"></use>
</svg>

    </span>
  </div>

    </li>
  </ul>

    <ul class="uni-footer__social-networks">
      
        
        <li class="uni-footer__social-item">
          <uni-cta
            emphasis="low"
            aria-label="Instagram"
            href="https://www.instagram.com/google/"
            icon-id-left="social-instagram" />
        </li>
      
      
        
          
          <li class="uni-footer__social-item">
            <uni-cta
              emphasis="low"
              aria-label="x.com"
              href="https://twitter.com/google"
              icon-id-left="social-x" />
          </li>
        
      
       
        
        <li class="uni-footer__social-item">
          <uni-cta
            emphasis="low"
            aria-label="YouTube"
            href="https://www.youtube.com/google"
            icon-id-left="social-youtube" />
        </li>
      
      
        
          
          <li class="uni-footer__social-item">
            <uni-cta
              emphasis="low"
              aria-label="Facebook"
              href="https://www.facebook.com/Google"
              icon-id-left="social-facebook" />
          </li>
        
       
      
          
        <li class="uni-footer__social-item">
          <uni-cta
            emphasis="low"
            aria-label="LinkedIn"
            href="https://www.linkedin.com/company/google"
            icon-id-left="social-linkedin" />
        </li>
       
      
    </ul>
  
</footer>
        
        

        
        <div id="base-scripts" data-scripts='[
              { "url": "/static/blogv2/js/csp/gtm.js?version=pr20261214-1839",
                "options": {
                  "async": false,
                  "defer": true
                }
              },
              { "url": "/static/keyword/js/all/index.js?version=pr20261214-1839",
                "options": {
                  "async": false,
                  "defer": false
                }
              },
              {
                "url": "https://www.gstatic.com/glue/cookienotificationbar/cookienotificationbar.min.js",
                "options": {
                  "async": false,
                  "defer": true
                },
                "attributes": {
                  "data-glue-cookie-notification-bar-category": "2B",
                  "data-glue-cookie-notification-bar-site-id": "blog.google"
                }
              }
            ]'></div>
        <div class="extra-scripts">
          
        
        <div async data-src="https://cdn.ampproject.org/amp-story-player-v0.js" data-id="amp-cdn"></div>
      
        </div>

        

    </body>
</html>
