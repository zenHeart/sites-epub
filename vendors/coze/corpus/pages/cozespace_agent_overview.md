<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,shrink-to-fit=no,viewport-fit=cover,minimum-scale=1,maximum-scale=1,user-scalable=no"><meta http-equiv="x-ua-compatible" content="ie=edge"><meta name="renderer" content="webkit"><meta name="layoutmode" content="standard"><meta name="imagemode" content="force"><meta name="wap-font-scale" content="no"><meta name="format-detection" content="telephone=no"><title data-react-helmet="true">概述</title><link href="//lf-arcosite.bytecdn.com/obj/arcosites/topic-cdn-1/static/css/main.0a4ac522c6.css" rel="stylesheet"><link href="//lf-arcosite.bytecdn.com/obj/arcosites/topic-cdn-1/static/css/async/3675.1729cb00c0.css" rel="stylesheet" /><link href="//lf-arcosite.bytecdn.com/obj/arcosites/topic-cdn-1/static/css/async/page.39c33e291d.css" rel="stylesheet" /><link href="//lf-arcosite.bytecdn.com/obj/arcosites/topic-cdn-1/static/css/async/rag-widget.89316741c1.css" rel="stylesheet" />  <link data-react-helmet="true" rel="canonical" href="https://docs.coze.cn/cozespace_agent_overview"/><link data-react-helmet="true" rel="icon" href="https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/0b65e655c77e4c2096530cbb7f65c350~tplv-goo7wpa0wc-topic.webp"/><link data-react-helmet="true" rel="alternate" type="text/markdown" href="/cozespace_agent_overview.md"/><link data-react-helmet="true" rel="alternate" type="text/plain" href="/llms.txt"/>
  <meta data-react-helmet="true" name="description" content="TRAE 轻量版支持创建和管理多个AI Agent，介绍了Agent类型、支持框架、能力对比、多人多Agent协作、管理设置及常见问题。如 TRAE 轻量版 Agent是原生智能体，云端和本地Agent可接入第三方框架，不同类型适用于不同场景，还支持项目协作与集中配置管理。"/><meta data-react-helmet="true" name="keywords" content="TRAE 轻量版,AI Agent,Agent类型,团队协作,管理设置"/><meta data-react-helmet="true" name="google-site-verification" content="bYRLfQ-NyrDoYH7ELmQzOhVz5qBW5RpEOMsH9sVAuqE"/>
  
<meta name="baidu-site-verification" content="codeva-mJmA0HNtAv" />

</head><body><div id="root"><div class="container-IT4TcI" data-topic-nav="true"><div class="container-lAGFGi"><a href="https://lite.trae.cn" class="brand-qR7tMP" target="_blank" rel="noreferrer"><img src="https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/0b65e655c77e4c2096530cbb7f65c350~tplv-goo7wpa0wc-topic.webp" alt="TRAE 轻量版" class="siteIcon-qohRRP"/><div class="title-VkV7Dt">TRAE 轻量版</div></a><div class="divider-rNUHDJ"></div><div class="tabs-xFWbDf"><a class="tab-JssokC" href="/guides_welcome" data-discover="true">TRAE 编程轻量版</a><a class="tab-JssokC" href="/ppt-plugin" data-discover="true">教程</a><a class="tab-JssokC" href="/coze_pro_billing_overview" data-discover="true">定价</a><a class="tab-JssokC" href="/cozespace_agent_overview" data-discover="true"><span>资源</span><span class="arrow-nKMrBv"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></a></div></div><div class="container-RisWb7"><div class="container-NSGsG0"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_1944_44928)"><path fill-rule="evenodd" clip-rule="evenodd" d="M6.66768 1.0369C7.03352 0.996085 7.33357 1.2987 7.33369 1.66679C7.33369 2.03497 7.03309 2.32921 6.66865 2.38163C5.98178 2.48048 5.32258 2.73131 4.74092 3.11991C3.97349 3.63269 3.37538 4.36191 3.02217 5.21464C2.66898 6.06735 2.57648 7.0057 2.75654 7.91093C2.93663 8.8161 3.38129 9.64798 4.03389 10.3006C4.68637 10.9529 5.51766 11.3969 6.42256 11.5769C7.32775 11.757 8.26617 11.6645 9.11885 11.3113C9.97157 10.9581 10.7008 10.36 11.2136 9.59257C11.6022 9.01082 11.854 8.3518 11.9528 7.66483C12.0053 7.30039 12.2985 7.00077 12.6667 7.00077C13.0349 7.00077 13.3374 7.29989 13.2966 7.66581C13.1904 8.61707 12.8573 9.53257 12.322 10.3338C12.1812 10.5444 12.026 10.7435 11.861 10.9334C11.9395 10.9678 12.0136 11.0156 12.0778 11.0799L14.8308 13.8318C15.1071 14.1081 15.1069 14.5564 14.8308 14.8328C14.5544 15.1092 14.1062 15.1092 13.8298 14.8328L11.0769 12.0808C10.9995 12.0035 10.9459 11.9119 10.9118 11.8152C10.5178 12.1081 10.0879 12.3539 9.62959 12.5437C8.53325 12.9979 7.32666 13.117 6.16279 12.8855C4.99891 12.654 3.92964 12.0821 3.09053 11.243C2.25147 10.4039 1.68043 9.33453 1.44893 8.17069C1.21745 7.00685 1.33564 5.80021 1.78975 4.70389C2.24386 3.60767 3.01314 2.67076 3.99971 2.01151C4.80086 1.4762 5.71649 1.14308 6.66768 1.0369ZM10.3503 1.54179C10.484 1.04235 11.1932 1.04235 11.3269 1.54179C11.5619 2.41957 12.2479 3.10561 13.1257 3.34061C13.6247 3.47452 13.6248 4.18237 13.1257 4.3162C12.2511 4.55034 11.5672 5.23297 11.3317 6.10721L11.3269 6.12675C11.1925 6.62492 10.4857 6.62483 10.3513 6.12675C10.1135 5.24388 9.42356 4.55405 8.54072 4.3162C8.04227 4.18195 8.04227 3.47486 8.54072 3.34061L8.56026 3.33475C9.43418 3.09922 10.1161 2.41608 10.3503 1.54179Z" fill="url(#paint0_linear_1944_44928)"></path></g><defs><linearGradient id="paint0_linear_1944_44928" x1="1.3335" y1="15.0401" x2="15.0379" y2="15.0401" gradientUnits="userSpaceOnUse"><stop offset="0.01" stop-color="#3B91FF"></stop><stop offset="0.4" stop-color="#0D5EFF"></stop><stop offset="0.995" stop-color="#C069FF"></stop></linearGradient><clipPath id="clip0_1944_44928"><rect width="16" height="16" fill="white"></rect></clipPath></defs></svg><input readonly="" class="input-tjtw6Q" type="text" placeholder="搜索"/></div><div class="themeIcon-EcSp2T"><span class="lightIcon-Qn95hG"><svg class="arco-icon" viewBox="5 5 22 22" fill="currentColor" xmlns="http://www.w3.org/2000/svg"><path d="M16.4092 22.9541C16.6349 22.9542 16.8182 23.1376 16.8184 23.3633V24.5908C16.8184 24.8167 16.6351 24.9999 16.4092 25H15.5908C15.3649 25 15.1816 24.8167 15.1816 24.5908V23.3633C15.1818 23.1375 15.365 22.9541 15.5908 22.9541H16.4092ZM10.2148 20.6279C10.3745 20.4686 10.6333 20.4686 10.793 20.6279L11.3721 21.207C11.5314 21.3667 11.5314 21.6255 11.3721 21.7852L10.5039 22.6533C10.3442 22.813 10.0856 22.8128 9.92578 22.6533L9.34668 22.0742C9.18721 21.9144 9.18704 21.6558 9.34668 21.4961L10.2148 20.6279ZM21.207 20.6279C21.3667 20.4686 21.6255 20.4686 21.7852 20.6279L22.6533 21.4961C22.813 21.6558 22.8128 21.9144 22.6533 22.0742L22.0742 22.6533C21.9144 22.8128 21.6558 22.813 21.4961 22.6533L20.6279 21.7852C20.4686 21.6255 20.4685 21.3667 20.6279 21.207L21.207 20.6279ZM16 10.2725C19.1631 10.2725 21.7275 12.8369 21.7275 16C21.7275 19.163 19.163 21.7275 16 21.7275C12.837 21.7275 10.2725 19.163 10.2725 16C10.2725 12.8369 12.8369 10.2725 16 10.2725ZM16 11.9092C13.7407 11.9092 11.9092 13.7407 11.9092 16C11.9092 18.2593 13.7407 20.0908 16 20.0908C18.2593 20.0908 20.0908 18.2593 20.0908 16C20.0908 13.7407 18.2593 11.9092 16 11.9092ZM8.63672 15.1816C8.86249 15.1818 9.0459 15.365 9.0459 15.5908V16.4092C9.04575 16.6349 8.8624 16.8182 8.63672 16.8184H7.40918C7.18334 16.8184 7.00015 16.635 7 16.4092V15.5908C7 15.3649 7.18325 15.1816 7.40918 15.1816H8.63672ZM24.5908 15.1816C24.8168 15.1816 25 15.3649 25 15.5908V16.4092C24.9999 16.635 24.8167 16.8184 24.5908 16.8184H23.3633C23.1376 16.8182 22.9542 16.6349 22.9541 16.4092V15.5908C22.9541 15.365 23.1375 15.1818 23.3633 15.1816H24.5908ZM9.92578 9.34668C10.0856 9.18713 10.3442 9.18699 10.5039 9.34668L11.3721 10.2148C11.5314 10.3746 11.5315 10.6333 11.3721 10.793L10.793 11.3711C10.6332 11.5309 10.3746 11.5309 10.2148 11.3711L9.34668 10.5039C9.18692 10.3441 9.18692 10.0846 9.34668 9.9248L9.92578 9.34668ZM21.4961 9.34668C21.6558 9.18699 21.9144 9.18713 22.0742 9.34668L22.6533 9.9248C22.8131 10.0846 22.8131 10.3441 22.6533 10.5039L21.7852 11.3711C21.6254 11.5309 21.3668 11.5309 21.207 11.3711L20.6279 10.793C20.4685 10.6333 20.4686 10.3746 20.6279 10.2148L21.4961 9.34668ZM16.4092 7C16.6351 7.00006 16.8184 7.18328 16.8184 7.40918V8.63672C16.8182 8.86247 16.635 9.04584 16.4092 9.0459H15.5908C15.365 9.04586 15.1818 8.86248 15.1816 8.63672V7.40918C15.1816 7.18327 15.3649 7.00004 15.5908 7H16.4092Z"></path></svg></span><span class="darkIcon-DTRRmR"><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-moon"><path d="M39.979 29.241c.11-.344-.23-.654-.574-.544-1.53.487-3.162.75-4.855.75-8.834 0-15.997-7.163-15.997-15.997 0-1.693.263-3.324.75-4.855.11-.344-.2-.684-.544-.574C11.939 10.19 7 16.576 7 24.114 7 33.44 14.56 41 23.886 41c7.538 0 13.923-4.94 16.093-11.759Z"></path></svg></span></div></div></div><div class="topic-rag-widget"><div><div class="topic-rag-agent-sideBtn"><span class="topic-rag-logo-light"><svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_2_6)"><path d="M36 0H12C5.37258 0 0 5.37258 0 12V36C0 42.6274 5.37258 48 12 48H36C42.6274 48 48 42.6274 48 36V12C48 5.37258 42.6274 0 36 0Z" fill="#262E3B"></path><path d="M24 13C24.8571 19.5185 27.8571 23.1852 33 24C27.8571 24.8148 24.8571 28.4815 24 35C23.1429 28.4815 20.1429 24.8148 15 24C20.1429 23.1852 23.1429 19.5185 24 13Z" fill="white"></path><path d="M33 16C33.5523 16 34 15.5523 34 15C34 14.4477 33.5523 14 33 14C32.4477 14 32 14.4477 32 15C32 15.5523 32.4477 16 33 16Z" fill="white"></path></g><defs><clipPath id="clip0_2_6"><rect width="48" height="48" fill="white"></rect></clipPath></defs></svg></span><span class="topic-rag-logo-dark"><svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_2_6)"><path d="M36 0H12C5.37258 0 0 5.37258 0 12V36C0 42.6274 5.37258 48 12 48H36C42.6274 48 48 42.6274 48 36V12C48 5.37258 42.6274 0 36 0Z" fill="#DFDFDF"></path><path d="M24 13C24.8571 19.5185 27.8571 23.1852 33 24C27.8571 24.8148 24.8571 28.4815 24 35C23.1429 28.4815 20.1429 24.8148 15 24C20.1429 23.1852 23.1429 19.5185 24 13Z" fill="#262E3B"></path><path d="M33 16C33.5523 16 34 15.5523 34 15C34 14.4477 33.5523 14 33 14C32.4477 14 32 14.4477 32 15C32 15.5523 32.4477 16 33 16Z" fill="#262E3B"></path></g><defs><clipPath id="clip0_2_6"><rect width="48" height="48" fill="#262E3B"></rect></clipPath></defs></svg></span></div></div><div class="topic-rag-chat-modal" style="right:-450px"><div class="topic-rag-header"><span style="display:flex"><span><svg width="24" height="24" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" role="img"><defs><linearGradient id="starGradient" x1="1.25" y1="35.735" x2="29.602" y2="29.277" gradientUnits="userSpaceOnUse"><stop offset="0.1" stop-color="#3B91FF"></stop><stop offset="0.5" stop-color="#0D5EFF"></stop><stop offset="0.85" stop-color="#C069FF"></stop></linearGradient></defs><path d="M20 8 Q22 18 29 19 Q22 20 20 30 Q18 20 11 19 Q18 18 20 8 Z" fill="url(#starGradient)"></path><circle cx="29" cy="12" r="1.2" fill="url(#starGradient)" fill-opacity="0.8"></circle></svg></span><span style="line-height:24px">AI 助手</span></span><div><button class="arco-btn arco-btn-text arco-btn-size-mini arco-btn-shape-square arco-btn-icon-only" type="button"><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-close"><path d="M9.857 9.858 24 24m0 0 14.142 14.142M24 24 38.142 9.858M24 24 9.857 38.142"></path></svg></button></div></div><div class="topic-rag-chat"><div class="topic-rag-chat-list"><div class="topic-rag-chat-welcome"><div class="topic-rag-chat-welcome-title"><span style="color:#737A87">TRAE</span><span> <!-- -->轻量版 AI 帮助与支持</span></div><div class="topic-rag-chat-welcome-desc">你好，我是 TRAE 轻量版 文档问答助手 🎉
你在阅读当前文档的过程中，无论对文档概念的解释，还是文档内容方面的疑问，都可以随时向我提问，我会全力为你解答</div><div class="topic-rag-chat-recommend"><div class="arco-space arco-space-horizontal arco-space-align-center"><div class="arco-space-item" style="margin-right:8px"><span style="display:flex;margin-left:4px"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_7153_28960)"><path d="M8.74957 12.2503C8.91055 12.2503 9.04139 12.3804 9.04156 12.5413V13.1253C9.04138 13.2862 8.91054 13.4163 8.74957 13.4163H5.24957C5.08863 13.4162 4.95859 13.2863 4.95855 13.1253C4.95855 12.9471 4.95855 12.7198 4.95855 12.5413C4.9586 12.3804 5.08862 12.2503 5.24957 12.2503H8.74957ZM6.94293 0.584296C7.44408 0.575011 7.94178 0.638334 8.41949 0.770819C8.57621 0.81436 8.65772 0.983814 8.60308 1.13703L8.39898 1.70832C8.34543 1.85841 8.18115 1.9368 8.02691 1.8968C7.68281 1.80731 7.32512 1.7651 6.96539 1.7718C6.28892 1.78443 5.62844 1.97088 5.05328 2.31183C4.47821 2.6528 4.00964 3.13544 3.69488 3.70832C3.38011 4.2812 3.23072 4.92414 3.26129 5.57062C3.29187 6.21711 3.50098 6.84481 3.86871 7.38801C4.23653 7.93135 4.74971 8.37118 5.35504 8.66047C5.56344 8.76018 5.69586 8.96698 5.69586 9.19367V10.4788H8.38238V9.19367C8.38238 8.96633 8.51483 8.75885 8.72418 8.65949C8.8826 8.58429 9.22645 8.36143 9.4732 8.19367C9.59698 8.10951 9.76577 8.12821 9.86578 8.23957L10.313 8.73762C10.4173 8.85392 10.409 9.02977 10.2818 9.12043C10.0386 9.29368 9.7153 9.48154 9.59723 9.54914V10.6029C9.59723 10.8875 9.48009 11.159 9.27398 11.3577C9.06788 11.5562 8.78934 11.6663 8.50152 11.6663H5.57574C5.28792 11.6663 5.01034 11.5562 4.80426 11.3577C4.59789 11.159 4.48004 10.8876 4.48004 10.6029V9.54816C3.82878 9.17354 3.2722 8.6594 2.85504 8.04328C2.36679 7.32201 2.0872 6.48684 2.04644 5.62531C2.00574 4.7639 2.20537 3.90803 2.62359 3.1468C3.04187 2.38552 3.66396 1.74739 4.4234 1.29719C5.18275 0.847044 6.05277 0.600868 6.94293 0.584296ZM9.81305 2.34308C9.91705 1.94211 10.4863 1.94074 10.5923 2.34113L10.6978 2.73957C10.8458 3.29999 11.2829 3.7381 11.8433 3.88605L12.2418 3.99055C12.6425 4.09637 12.641 4.66593 12.2398 4.76984L11.8482 4.87141C11.2847 5.01743 10.8436 5.45602 10.6949 6.01887L10.5923 6.40851C10.4865 6.80928 9.91691 6.80787 9.81305 6.40656L9.71441 6.02473C9.56781 5.45829 9.12553 5.01519 8.55914 4.86848L8.17633 4.76984C7.7753 4.66583 7.77385 4.09646 8.17437 3.99055L8.56402 3.88801C9.12708 3.73933 9.56653 3.29847 9.71246 2.73469L9.81305 2.34308Z" fill="url(#paint0_linear_7153_28960)"></path></g><defs><linearGradient id="paint0_linear_7153_28960" x1="2.04126" y1="13.4163" x2="12.5415" y2="13.4163" gradientUnits="userSpaceOnUse"><stop offset="0.01" stop-color="#3B91FF"></stop><stop offset="0.4" stop-color="#0D5EFF"></stop><stop offset="0.995" stop-color="#C069FF"></stop></linearGradient><clipPath id="clip0_7153_28960"><rect width="14" height="14" fill="white"></rect></clipPath></defs></svg></span></div><div class="arco-space-item">推荐问题</div></div><div class="arco-space arco-space-vertical topic-rag-chat-recommend-list"><div class="arco-space-item" style="margin-bottom:8px"><div><span class="arco-link topic-rag-chat-recommend-question">扣子改名字了吗？<svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-arrow-right"><path d="m27.728 11.27 12.728 12.728-12.728 12.728M5 24h34.295"></path></svg></span></div></div><div class="arco-space-item" style="margin-bottom:8px"><div><span class="arco-link topic-rag-chat-recommend-question">TRAE 轻量版是什么？<svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-arrow-right"><path d="m27.728 11.27 12.728 12.728-12.728 12.728M5 24h34.295"></path></svg></span></div></div><div class="arco-space-item"><div><span class="arco-link topic-rag-chat-recommend-question">TRAE 轻量版如何收费？<svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-arrow-right"><path d="m27.728 11.27 12.728 12.728-12.728 12.728M5 24h34.295"></path></svg></span></div></div></div></div></div><div class="topic-rag-chat-list-actions"><div class="topic-rag-chat-new-btn"><button style="border-radius:4px;height:28px" class="arco-btn arco-btn-outline arco-btn-size-mini arco-btn-shape-square arco-btn-disabled" type="button" disabled=""><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-plus"><path d="M5 24h38M24 5v38"></path></svg><span>新对话</span></button></div></div><div></div></div><div class="topic-rag-chat-bottom"><div class="topic-rag-chat-input-border"><div class="topic-rag-chat-input"><textarea class="arco-textarea topic-rag-chat-textarea" placeholder="输入您的问题..."></textarea><button style="color:#c7ccd6" class="arco-btn arco-btn-text arco-btn-size-small arco-btn-shape-square arco-btn-icon-only arco-btn-disabled topic-rag-chat-send" type="button" disabled=""><svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><g clip-path="url(#clip0_7153_32885)"><path fill-rule="evenodd" clip-rule="evenodd" d="M4.875 4.50105V9.37605L4.8779 9.44199C4.89332 9.61674 4.96965 9.78136 5.09467 9.90638L7.18934 12.001L5.09467 14.0957L5.05009 14.1444C4.93743 14.2789 4.875 14.4492 4.875 14.626V19.501L4.877 19.5571C4.91534 20.0925 5.49859 20.4219 5.98164 20.1608L19.8566 12.6608L19.909 12.6299C20.3805 12.326 20.363 11.615 19.8566 11.3413L5.98164 3.84127L5.93134 3.81635C5.44214 3.59551 4.875 3.95195 4.875 4.50105ZM7.18934 12.001L6.44045 12.75H12.0001C12.2072 12.75 12.3751 12.5821 12.3751 12.375V11.625C12.3751 11.4179 12.2072 11.25 12.0001 11.25H6.43835L7.18934 12.001Z" fill="currentColor"></path></g><defs><clipPath id="clip0_7153_32885"><rect width="18" height="18" fill="white" transform="translate(3 3)"></rect></clipPath></defs></svg></button></div></div></div></div></div></div><div class="floatingEntry-vueVAD"><div class="floatingEntryButton-FSWoD4">文档反馈</div></div><div class="container-EO_NtE"><div class="content-OAy9RZ"><div class="container-RkwAC2" data-topic-tree="true"><div class="content-KOLZ20"><div id="tree-node-6a3b8acf4bdbc784e3cbd81c" class="nodeWrapper-woTZn5" data-tree-level="0"><a class="nodeContent-GigwSX" style="margin-left:8px" href="/what_is_coze" data-discover="true"><span class="nodeTitle-ONnqtP" title="什么是 TRAE 轻量版">什么是 TRAE 轻量版</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd823" class="nodeWrapper-woTZn5" data-tree-level="0"><div to="/" class="nodeContent-GigwSX" style="margin-left:8px"><span class="nodeTitle-ONnqtP" title="快速开始">快速开始</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a3b8acf4bdbc784e3cbd831" class="nodeWrapper-woTZn5" data-tree-level="0"><div to="/" class="nodeContent-GigwSX" style="margin-left:8px"><span class="nodeTitle-ONnqtP" title="了解功能">了解功能</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a9e80b47ae6de79d68c2cfc" class="nodeWrapper-woTZn5" data-tree-level="0"><div to="/" class="nodeContent-GigwSX" style="margin-left:8px"><span class="nodeTitle-ONnqtP" title="开始工作">开始工作</span><span class="arrow-l0IAct expanded-jh8lWp"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div><div class="children-Z8xymb"><div id="tree-node-6a3b8acf4bdbc784e3cbd91d" class="nodeWrapper-woTZn5" data-tree-level="1"><div to="/" class="nodeContent-GigwSX" style="margin-left:24px"><span class="nodeTitle-ONnqtP" title="定制 Agent">定制 Agent</span><span class="arrow-l0IAct expanded-jh8lWp"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div><div class="children-Z8xymb"><div id="tree-node-6a3b8acf4bdbc784e3cbd92c" class="nodeWrapper-woTZn5" data-tree-level="2"><a class="nodeContent-GigwSX active-dE_WV_" style="margin-left:40px" href="/cozespace_agent_overview" data-discover="true"><span class="nodeTitle-ONnqtP" title="概述">概述</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd934" class="nodeWrapper-woTZn5" data-tree-level="2"><a class="nodeContent-GigwSX" style="margin-left:40px" href="/cozespace_coze_agent" data-discover="true"><span class="nodeTitle-ONnqtP" title="扣子 Agent">扣子 Agent</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd939" class="nodeWrapper-woTZn5" data-tree-level="2"><a class="nodeContent-GigwSX" style="margin-left:40px" href="/cozespace_cloud_agent" data-discover="true"><span class="nodeTitle-ONnqtP" title="三方精选 Agent">三方精选 Agent</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd943" class="nodeWrapper-woTZn5" data-tree-level="2"><a class="nodeContent-GigwSX" style="margin-left:40px" href="/cozespace_local_agent" data-discover="true"><span class="nodeTitle-ONnqtP" title="本地 Agent">本地 Agent</span></a></div></div></div><div id="tree-node-6a3b8acf4bdbc784e3cbd924" class="nodeWrapper-woTZn5" data-tree-level="1"><div to="/" class="nodeContent-GigwSX" style="margin-left:24px"><span class="nodeTitle-ONnqtP" title="项目协作">项目协作</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a3b8acf4bdbc784e3cbd838" class="nodeWrapper-woTZn5" data-tree-level="1"><div to="/" class="nodeContent-GigwSX" style="margin-left:24px"><span class="nodeTitle-ONnqtP" title="AI 编程">AI 编程</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a3b8acf4bdbc784e3cbd840" class="nodeWrapper-woTZn5" data-tree-level="1"><a class="nodeContent-GigwSX" style="margin-left:24px" href="/cozespace_video" data-discover="true"><span class="nodeTitle-ONnqtP" title="视频创作">视频创作</span></a></div></div></div><div id="tree-node-6a9ea8f07ae6de79d69632b1" class="nodeWrapper-woTZn5" data-tree-level="0"><div to="/" class="nodeContent-GigwSX" style="margin-left:8px"><span class="nodeTitle-ONnqtP" title="开发扩展能力">开发扩展能力</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a9e81417ae6de79d68c57a7" class="nodeWrapper-woTZn5" data-tree-level="0"><div to="/" class="nodeContent-GigwSX" style="margin-left:8px"><span class="nodeTitle-ONnqtP" title="管理与设置">管理与设置</span><span class="arrow-l0IAct"><svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"></path></svg></span></div></div><div id="tree-node-6a3b8acf4bdbc784e3cbd888" class="nodeWrapper-woTZn5" data-tree-level="0"><a class="nodeContent-GigwSX" style="margin-left:8px" href="/cozespace_coze_billing_overview" data-discover="true"><span class="nodeTitle-ONnqtP" title="套餐与定价">套餐与定价</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd88f" class="nodeWrapper-woTZn5" data-tree-level="0"><a class="nodeContent-GigwSX" style="margin-left:8px" href="/cozespace_coze_app_faq" data-discover="true"><span class="nodeTitle-ONnqtP" title="TRAE 轻量版常见问题">TRAE 轻量版常见问题</span></a></div><div id="tree-node-6a3b8acf4bdbc784e3cbd896" class="nodeWrapper-woTZn5" data-tree-level="0"><a class="nodeContent-GigwSX" style="margin-left:8px" href="/cozespace_help_and_support" data-discover="true"><span class="nodeTitle-ONnqtP" title="获取帮助">获取帮助</span></a></div></div><div class="resizeHandle-lop5IL" role="separator" aria-orientation="vertical" aria-label="拖拽调整目录宽度"></div></div><div data-topic-doc="true" class="container-h8FsmA"><div class="content-gmBCKL"><div class="container-qOTtH7" data-topic-doc-header="true"><div class="main-HmKTLR"><div class="breadcrumb-i7qXyA"><span>开始工作</span><span class="separator-KB9yMa">/</span><span>定制 Agent</span><span class="separator-KB9yMa">/</span><span class="currentCrumb-OqBki6">概述</span></div><div class="titleContainer-hr8uxx"><h1 id="doc_title" class="title-C1b1pA" data-h0="true">概述</h1><div class="actions-qfEaDN"><div class="copyButton-bnyWaE"><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="copyIcon-iTB4A1 arco-icon arco-icon-copy"><path d="M20 6h18a2 2 0 0 1 2 2v22M8 16v24c0 1.105.891 2 1.996 2h20.007A1.99 1.99 0 0 0 32 40.008V15.997A1.997 1.997 0 0 0 30 14H10a2 2 0 0 0-2 2Z"></path></svg><span>复制页面</span></div><div class="moreButton-ZJ3qDg"><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="arco-icon arco-icon-down"><path d="M39.6 17.443 24.043 33 8.487 17.443"></path></svg></div></div></div></div></div><div class="topic-markdown" data-topic-doc-content="true"><p>TRAE 轻量版支持创建和管理多个 AI Agent，你可以把它理解为<strong>组建一支 AI 团队</strong>——每个成员各司其职，和你一起协同完成工作。</p>
<h2 id="8e1e368a" tabindex="-1">Agent 类型介绍</h2>
<p>TRAE 轻量版提供统一入口，将不同 Agent 汇聚到同一会话中，统一管理、调用和协作。扣子 Agent 是 TRAE 轻量版原生智能体，内置长期记忆、日程、邮箱、云电脑等 TRAE 轻量版工作台能力，适合开箱即用；三方精选 Agent 和本地 Agent 则更偏向接入第三方 Agent 框架，如 OpenClaw、Claude Code、Codex CLI 和 Hermes。三方精选 Agent 运行在 TRAE 轻量版的云设备中，24 小时稳定在线；本地 Agent 运行在你的电脑上，可以访问本机文件、代码、软件和系统资源。具体对比如下表所示：</p>
<!-- @cols-width: 121,419,179,130 -->
<div class="topic-table-container">
<table class="topic-table-fixed">
<colgroup><col style="width: 121px;" /><col style="width: 419px;" /><col style="width: 179px;" /><col style="width: 130px;" /></colgroup><thead>
<tr>
<th><strong>Agent 类型</strong></th>
<th><strong>简介</strong></th>
<th><strong>适用场景</strong></th>
<th><strong>支持的框架</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p><strong>扣子 Agent</strong></p>
</td>
<td>
<p>TRAE 轻量版原生 Agent，内置长期记忆、日程、邮箱、云电脑、云手机等完整 TRAE 轻量版工作台能力，能够持续积累你的偏好与知识。</p>
<p>提供投资顾问、小红书创作、数据分析等多种职业模板，开箱即用。</p>
</td>
<td>
<p>内容创作、日常办公、行业助手等大多数场景。</p>
</td>
<td>
<p>扣子 Agent</p>
</td>
</tr>
<tr>
<td>
<p><strong>三方精选 Agent</strong></p>
</td>
<td>
<p>将 Claude Code、Codex CLI、OpenClaw、Hermes 框架部署在 TRAE 轻量版云电脑中运行，不依赖本机在线，支持稳定运行、统一部署和团队协作。</p>
<p>模型调用、云电脑资源、权限、计费、限流等均由 TRAE 轻量版统一调控。</p>
</td>
<td>
<p>需要使用主流 Agent 框架，但不想自己维护服务器或本地环境。</p>
</td>
<td>
<p>OpenClaw、Claude Code、Codex CLI、Hermes</p>
</td>
</tr>
<tr>
<td><strong>本地 Agent</strong></td>
<td>接入你本机已在运行的 Claude Code、Codex CLI、OpenClaw、Hermes，复用本地项目、工具链和私有配置，可访问本机文件、代码和系统资源。</td>
<td>已在本地部署主流 Agent</td>
<td>OpenClaw、Claude Code、Codex CLI、Hermes</td>
</tr>
</tbody>
</table>
</div><h2 id="c8ea08e5" tabindex="-1">支持的框架</h2>
<p>Agent 类型决定运行环境，框架则决定能力侧重点和适用任务。目前 TRAE 轻量版支持基于如下 Agent 框架，创建 Agent。</p>
<div class="topic-cols-container cols">
<div style="width: 25%" class="topic-col-item">
<p><strong>扣子 Agent</strong></p>
<p>工业级 Harness，原生适配国产大模型，具备完整工具调用、记忆与云资源能力。</p>
<p>适用于：内容创作、办公协作、行业专家助手</p>
</div><div style="width: 25%" class="topic-col-item">
<p><strong>OpenClaw</strong></p>
<p>开源社区驱动的强大个人助理，支持自定义插件与灵活拓展。</p>
<p>适用于：长任务、技能和多渠道自动化</p>
</div><div style="width: 25%" class="topic-col-item">
<p><strong>Claude Code</strong></p>
<p>命令行编程智能体，擅长理解代码库、编辑文件和处理复杂开发任务。</p>
<p>适用于：代码协作和工程执行</p>
</div><div style="width: 25%" class="topic-col-item">
<p><strong>Codex CLI</strong></p>
<p>可以在本地终端运行的编程智能体，能够在指定目录中读取、修改和运行你机器上的代码。</p>
<p>适用于：代码协作和工程执行</p>
</div><div style="width: 25%" class="topic-col-item">
<p><strong>Hermes</strong></p>
<p>具备长期记忆和自进化能力的 Agent ，能够在持续任务中沉淀经验、生成技能。</p>
<p>适用于：知识沉淀与技能迭代</p>
</div></div>
<h2 id="5e5562d6" tabindex="-1">Agent 能力对比</h2>
<p>三种 Agent 具备的 TRAE 轻量版工作台能力边界不同，核心功能说明如下：</p>
<!-- @cols-width: 195,176,194,169 -->
<div class="topic-table-container">
<table class="topic-table-fixed">
<colgroup><col style="width: 195px;" /><col style="width: 176px;" /><col style="width: 194px;" /><col style="width: 169px;" /></colgroup><thead>
<tr>
<th><strong>能力</strong></th>
<th><strong>扣子 Agent</strong></th>
<th><strong>三方精选 Agent</strong></th>
<th><strong>本地 Agent</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>日程</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
<tr>
<td>邮箱</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
<tr>
<td>文件</td>
<td>✔️</td>
<td>✔️</td>
<td>➖</td>
</tr>
<tr>
<td>渠道</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
<tr>
<td>技能</td>
<td>✔️</td>
<td>✔️</td>
<td>➖</td>
</tr>
<tr>
<td>云手机</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
<tr>
<td>云电脑</td>
<td>✔️</td>
<td>✔️</td>
<td>➖</td>
</tr>
<tr>
<td>后台任务</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
<tr>
<td>分享对话</td>
<td>✔️</td>
<td>✔️</td>
<td>✔️</td>
</tr>
<tr>
<td>搜索对话历史</td>
<td>✔️</td>
<td>✔️</td>
<td>✔️</td>
</tr>
<tr>
<td>模型切换</td>
<td>✔️</td>
<td>✔️</td>
<td>➖</td>
</tr>
<tr>
<td>协作（加入项目）</td>
<td>✔️</td>
<td>✔️</td>
<td>✔️</td>
</tr>
<tr>
<td>桌面端本地文件操作</td>
<td>✔️</td>
<td>➖</td>
<td>➖</td>
</tr>
</tbody>
</table>
</div><h2 id="bfae8b36" tabindex="-1">多人多 Agent 协作</h2>
<p>TRAE 轻量版支持以项目维度展开协作。在项目中，你可以和 Agent 围绕一个主题持续沟通，也可以邀请人类成员和多个 Agent 加入，一起补充信息、分配任务、确认结果并沉淀产出。项目成员可以负责需求沟通、任务分配、结果确认和决策把关；不同 Agent 则根据各自能力承担内容创作、代码开发、本地操作等具体执行工作。例如：</p>
<ul data-style="0">
<li>多位团队成员可以共同参与项目，分别提出需求、补充背景、评审结果或做关键决策。</li>
<li>让多个 Agent 分工处理复杂任务，例如资料整理、内容生成、代码开发、审核发布等。</li>
<li>和 Agent 围绕固定主题长期沟通，保留独立的讨论记录。</li>
</ul>
<p>通过在一个项目中同时组织多个人类成员和多个 Agent，TRAE 轻量版可以支持更接近真实团队协作的工作方式，让复杂任务在同一上下文中被拆解、执行、评审和交付。</p>
<h2 id="12b4930f" tabindex="-1">Agent 管理与设置</h2>
<p>TRAE 轻量版提供统一的 Agent 管理能力，支持对不同类型 Agent 进行集中配置与管理。更多信息，请参考<a href="/cozespace/agent_management" target="_blank">Agent 管理与设置</a>。</p>
<ul data-style="0">
<li>Agent 信息：查看或修改 Agent 名称和介绍。</li>
<li>技能：为 Agent 添加技能，使其能够按需、稳定地执行专业任务。</li>
<li>模型：根据不同业务场景，为 Agent 灵活切换大语言模型。</li>
<li>渠道：将当前 Agent 一键发布至飞书、微信渠道，实现多端直接对话。</li>
<li>授权文件夹 ：管理 Agent 可访问的本地文件夹与文件权限。</li>
</ul>
<h2 id="6e5bc0d7" tabindex="-1">常见问题</h2>
<ul data-style="0">
<li><a href="/cozespace/coze_app_faq#435408d4" target="_blank">扣子 Agent、三方精选 Agent 和本地 Agent 有什么区别？</a></li>
<li><a href="/cozespace/coze_app_faq#deeab9fb" target="_blank">如何选择 扣子 Agent、三方精选 Agent 和本地 Agent ？</a></li>
<li><a href="/cozespace/coze_app_faq#0d84fe5d" target="_blank">三方精选 Agent 和本地 Agent 有什么区别？</a></li>
<li><a href="/cozespace/coze_app_faq#3bd3c1c1" target="_blank">创建 Agent 之后如何查看 Agent 类型？</a></li>
<li><a href="/cozespace/coze_app_faq#95b5814e" target="_blank">为什么我的 Agent 必须部署在云电脑上？</a></li>
</ul>
</div><div class="container-ApkkZZ" data-topic-doc-footer="true"><div class="metaRow-ldqKEo"><div class="feedback-yTsEsj"><div class="feedbackTitle-UYegOR">文档对您有帮助吗?</div><div class="feedbackActions-hzIGU9"><button type="button" class="feedbackButton-GuivRC "><span class="feedbackButtonIcon-PqHraK "></span><span>有帮助</span></button><button type="button" class="feedbackButton-GuivRC "><span class="feedbackButtonIcon-PqHraK feedbackButtonIconDislike-FBH16L"></span><span>无帮助</span></button></div></div></div><div class="divider-sbHpm5"></div><div class="neighborList-cu6NCC"><a class="card-T4zaCm " href="/mcp" data-discover="true"><div class="cardLabel-sDu1uC "><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="cardIcon-mIgMBZ arco-icon arco-icon-arrow-left"><path d="M20.272 11.27 7.544 23.998l12.728 12.728M43 24H8.705"></path></svg><span>上一篇</span></div><div class="cardTitle-yINH12 ">MCP</div></a><a class="card-T4zaCm nextCard-lFoioT" href="/cozespace_coze_agent" data-discover="true"><div class="cardLabel-sDu1uC nextCardLabel-Qi4XVq"><span>下一篇</span><svg fill="none" stroke="currentColor" stroke-width="4" viewBox="0 0 48 48" aria-hidden="true" focusable="false" class="cardIcon-mIgMBZ arco-icon arco-icon-arrow-right"><path d="m27.728 11.27 12.728 12.728-12.728 12.728M5 24h34.295"></path></svg></div><div class="cardTitle-yINH12 nextCardTitle-cRAZDs">扣子 Agent</div></a></div></div></div><div class="container-PtuqqI" data-topic-anchor="true"><div class="arco-anchor"><div class="arco-anchor-list"><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="Agent 类型介绍" href="#8e1e368a" data-href="#8e1e368a">Agent 类型介绍</a></div><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="支持的框架" href="#c8ea08e5" data-href="#c8ea08e5">支持的框架</a></div><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="Agent 能力对比" href="#5e5562d6" data-href="#5e5562d6">Agent 能力对比</a></div><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="多人多 Agent 协作" href="#bfae8b36" data-href="#bfae8b36">多人多 Agent 协作</a></div><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="Agent 管理与设置" href="#12b4930f" data-href="#12b4930f">Agent 管理与设置</a></div><div class="arco-anchor-link" style="margin-left:10px"><a class="arco-anchor-link-title" title="常见问题" href="#6e5bc0d7" data-href="#6e5bc0d7">常见问题</a></div></div></div></div></div></div></div></div>
</body></html>