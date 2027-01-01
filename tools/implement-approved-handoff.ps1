param([string]$ApprovedBlocks)
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot
$b=Get-Content -LiteralPath $ApprovedBlocks -Raw | ConvertFrom-Json
$utf8=[Text.UTF8Encoding]::new($false)
function Save($path,$text){[IO.File]::WriteAllText((Join-Path $root $path),$text,$utf8)}
function E($s){[Net.WebUtility]::HtmlEncode([string]$s)}
function P($i){'<p>'+(E $b[$i])+'</p>'}
function H($i){'<h2>'+(E $b[$i])+'</h2>'}
$consult='<a class="action" href="https://calendar.app.google/CFU1yh6iQrCjEUZ2A">Book a Consultation</a>'
$quote='<a class="action" href="request-a-custom-quote.html">Request a Custom Quote</a>'
$hours='<section class="business-hours"><h2>BUSINESS HOURS</h2><p>Monday through Friday: 8:00 AM to 5:00 PM PT<br>Saturday: 10:00 AM to 2:00 PM PT<br>Sunday: Closed</p></section>'
$nav='<div class="nav-family"><a href="accounts-billing.html" aria-haspopup="true" aria-expanded="false">Accounts &amp; Billing</a><div class="nav-panel" hidden><a href="accounts-billing.html">Accounts &amp; Billing Overview</a><a href="customer-invoicing.html">Customer Invoicing</a><a href="payment-follow-ups.html">Payment Follow-Ups</a><a href="vendor-bill-management.html">Vendor Bill Management</a><a href="payment-coordination.html">Payment Coordination</a></div></div><a href="packages.html">Packages</a>'
$template=[IO.File]::ReadAllText((Join-Path $root 'services.html'))
$header=[regex]::Match($template,'(?s)<header.*?</header>').Value
$header=$header.Replace('<a href="notes.html" data-i18n="notes">',$nav+'<a href="notes.html" data-i18n="notes">')
$tail=$template.Substring($template.IndexOf('<footer'))
$tail=$tail.Replace('<nav class="footer-cities"',$hours+'<nav class="footer-cities"').Replace('<a href="notes.html" data-i18n="notes">','<a href="accounts-billing.html">Accounts &amp; Billing</a><a href="packages.html">Packages</a><a href="notes.html" data-i18n="notes">')
function Page($route,$title,$intro,$body,$scripts=''){
 $desc=E $intro
 Save $route ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+(E $title)+' | Paper Trail</title><meta name="description" content="'+$desc+'"><link rel="canonical" href="https://www.papertrailusa.com/'+$route+'"><link rel="icon" href="favicon.svg"><link rel="stylesheet" href="assets/site.css"><link rel="stylesheet" href="assets/presentation.css"><link rel="stylesheet" href="assets/design.css"><link rel="stylesheet" href="assets/quote-services.css"><script src="assets/local-review-safety.js"></script></head><body class="pt-preview pt-approved"><a class="skip" href="#main">Skip to content</a>'+$header+'<main id="main" class="approved-main"><section class="approved-hero"><p class="eyebrow">PAPER TRAIL</p><h1>'+(E $title)+'</h1><p class="approved-lead">'+$desc+'</p></section>'+$body+'</main>'+$scripts+$tail)
}
function CopyBlocks($start,$end){
 $html='';$list=$false
 for($i=$start;$i -le $end;$i++){$s=$b[$i];if($s -match '^PAPER TRAIL  \|' -or $s -match '^\d+$' -or $s -match '^CTA:'){continue}
  if($s.StartsWith([string][char]8226)){if(!$list){$html+='<ul class="included-list">';$list=$true};$html+='<li>'+(E $s.Substring(2))+'</li>';continue}
  if($list){$html+='</ul>';$list=$false}
  if($s.Length -lt 100 -and $s -notmatch '[.!?]$'){$html+='<h2>'+(E $s)+'</h2>'}else{$html+='<p>'+(E $s)+'</p>'}
 };if($list){$html+='</ul>'};return $html
}
$services=@(@('accounts-billing.html',24,25,26,40),@('customer-invoicing.html',43,44,45,56),@('payment-follow-ups.html',61,62,63,74),@('vendor-bill-management.html',77,78,79,92),@('payment-coordination.html',95,96,97,108))
foreach($s in $services){$body='<article class="approved-copy">'+(CopyBlocks $s[3] $s[4])+'<div class="approved-actions"><a class="action" href="packages.html#accounts-billing">View Accounts &amp; Billing Packages</a>'+$consult+'</div></article>';Page $s[0] ($b[$s[1]] -replace '^Hero heading: ','') $b[$s[2]] $body}
function Plans($ids){$s='<div class="pricing-grid">';foreach($i in $ids){$parts=$b[$i] -split ' \| ';$s+='<article class="price-card"><h3>'+(E $parts[0])+'</h3><p class="price">'+(E $parts[1])+'</p>'+(P ($i+1))+$consult+'</article>'};return $s+'</div>'}
function Checklist($heading,$start,$end){$s='<section class="shared-inclusions">'+(H $heading)+'<ul class="checklist">';foreach($i in $start..$end){$s+='<li><span aria-hidden="true">&#10003;</span><span>'+(E $b[$i].Substring(2))+'</span></li>'};return $s+'</ul></section>'}
$body='<nav class="package-jumps" aria-label="Package categories"><a href="#monthly-bookkeeping">Monthly Bookkeeping</a><a href="#accounts-billing">Accounts &amp; Billing</a><a href="#bookkeeping-repair">Bookkeeping Repair</a></nav><section id="monthly-bookkeeping" class="package-section">'+(H 115)+(P 116)+(Plans @(117,119,121))+(Checklist 123 124 132)+(P 133)+'<article class="enterprise-card">'+(H 134)+(P 135)+$quote+'</article></section><section id="accounts-billing" class="package-section">'+(H 139)+(P 140)+(Plans @(141,143,145))+(Checklist 147 148 154)+(P 155)+'<article class="enterprise-card">'+(H 156)+(P 157)+$quote+'</article></section><section id="bookkeeping-repair" class="package-section">'+(H 159)+(P 160)+(CopyBlocks 161 172)+'<div class="approved-actions">'+$quote+$consult+'</div></section><section class="approved-copy billing-terms">'+(CopyBlocks 174 178)+'</section>'
Page 'packages.html' 'PACKAGES' $b[114] $body
$routes=@('enterprise-monthly-bookkeeping-quote.html','enterprise-accounts-billing-quote.html','bookkeeping-repair-quote.html')
$keys=@('monthly','billing','repair')
$body=(H 184)+'<div class="selection-grid">'
for($j=0;$j -lt 3;$j++){$i=185+$j*3;$body+='<article class="selection-card"><span class="selection-number">0'+($j+1)+'</span><h2>'+(E $b[$i])+'</h2>'+(P ($i+1))+'<a class="action" data-quote-select="'+$keys[$j]+'" href="'+$routes[$j]+'">'+(E ($b[$i+2] -replace '^Selection action: ','').TrimEnd('.'))+'</a></article>'}
$body+='</div>'
Page 'request-a-custom-quote.html' 'REQUEST A CUSTOM QUOTE' $b[181] $body '<script defer src="assets/custom-quote.js"></script>'
$configs=@(@(196,197,198,217,220),@(222,223,224,247,250),@(252,253,254,274,276))
for($j=0;$j -lt 3;$j++){
 $c=$configs[$j];$body='<a class="back-selection" href="request-a-custom-quote.html?selected='+$keys[$j]+'">Back to Service Selection</a><form id="quote-questionnaire" data-service="'+(E $b[185+$j*3])+'" data-service-key="'+$keys[$j]+'"><div class="questionnaire-sections">';$opened=$false
 for($i=$c[2];$i -le $c[3];$i++){$s=$b[$i];if($s -match '^PAPER TRAIL  \|' -or $s -match '^\d+$'){continue};if(!$s.StartsWith([string][char]8226)){if($opened){$body+='</fieldset>'};$body+='<fieldset><legend>'+(E $s)+'</legend>';$opened=$true;continue}
  $s=$s.Substring(2);$q=$s.Substring(0,$s.IndexOf('?')+1);$hint=$s.Substring($s.IndexOf('?')+1).Trim();$id='q'+$i
  $body+='<div class="quote-field" data-question="'+(E $q)+'"><label for="'+$id+'">'+(E $q)+'</label><p id="'+$id+'-hint" class="field-hint">'+(E $hint)+'</p>'
  $multi=$hint -match 'Allow multiple selections';$opts=$hint -replace '\. Allow multiple selections.*$','' -replace '\. If yes.*$','' -replace '\. Describe if yes.*$',''
  if($multi -or ($opts -match ', ' -and $opts -notmatch 'Numeric|Number|Month and year|Single line')){
   if($i -eq 205){$choices=@('501 to 1,000','1,001 to 2,500','2,501 to 5,000','Above 5,000','Not sure')}elseif($i -eq 269){$choices=@('Duplicate transactions','Missing entries','Incorrectly categorized items','Unreconciled accounts','Other specific errors','Not sure')}else{$choices=($opts.TrimEnd('.') -split ', ')}
   if($multi){$body+='<div class="quote-options">';foreach($choice in $choices){$body+='<label><input type="checkbox" name="'+$id+'" value="'+(E $choice)+'"> '+(E $choice)+'</label>'};$body+='</div>'}else{$body+='<select id="'+$id+'" name="'+$id+'" required aria-describedby="'+$id+'-hint"><option value="">Select an answer</option>';foreach($choice in $choices){$body+='<option>'+(E $choice)+'</option>'};$body+='</select>'}
  }elseif($hint -match 'Paragraph' -or $i -eq 257){$body+='<textarea id="'+$id+'" name="'+$id+'" rows="4" required aria-describedby="'+$id+'-hint"></textarea>'}else{$body+='<input id="'+$id+'" name="'+$id+'" type="text" maxlength="1000" required aria-describedby="'+$id+'-hint">'}
  if($hint -match 'If yes|Describe if yes|explanation|other|custom'){$body+='<label class="field-hint" for="'+$id+'-extra">Additional details, if applicable</label><textarea id="'+$id+'-extra" name="'+$id+'-extra" rows="2"></textarea>'};$body+='</div>'
 }
 $body+='</fieldset></div><button class="action" type="submit">Continue to Contact Details and Documents</button><p id="quote-status" role="status" aria-live="polite"></p></form><section id="quote-contact" class="quote-contact" hidden><h2>Contact details and attachments</h2><p>'+(E ($b[$c[4]] -replace '^Upload guidance: ',''))+'</p>'
 if($j -eq 2){$body+='<p>'+(E ($b[277] -replace '^Important copy directly beneath the upload field: ',''))+'</p>'}
 $body+='<div id="quote-details-review"></div><button type="button" class="action quiet" id="edit-quote">Edit questionnaire answers</button><p>Paper Trail Quote Authorization</p><p>'+(E $b[289])+'</p><div id="hubspot-quote-container"></div><p id="hubspot-status" role="status"></p></section><section id="quote-success" hidden tabindex="-1"><h2>YOUR REQUEST HAS BEEN RECEIVED</h2>'+(P 292)+'</section>'
 Page $routes[$j] ($b[$c[0]] -replace '^Page title: ','') $b[$c[1]] $body '<script defer src="assets/custom-quote.js"></script>'
}
# Surgical updates, excluding blog and question article navigation/content.
$targets=@('index.html','about.html','services.html','paper-trail-services.html','paper-trail-monthly-bookkeeping.html','past-due-bookkeeping.html','balancing-corrections.html','year-end-bookkeeping.html','tax-ready-bookkeeping.html','transaction-categorization.html','income-expense-tracking.html','bank-credit-card-balancing.html','accounts-payable-receivable.html','monthly-financial-reports.html','monthly-bookkeeping-review.html','areas-we-serve.html','nationwide-bookkeeping.html','los-angeles-county.html','faq.html','notes.html')
foreach($route in $targets){$html=[IO.File]::ReadAllText((Join-Path $root $route));$html=$html.Replace('<a href="notes.html" data-i18n="notes">',$nav+'<a href="notes.html" data-i18n="notes">');$html=$html.Replace('<nav class="footer-cities"',$hours+'<nav class="footer-cities"');$html=$html.Replace('</head>','<link rel="stylesheet" href="assets/quote-services.css"></head>')
 if($route -eq 'areas-we-serve.html'){$html=$html.Replace('<div class="contact-intro">','<div class="contact-approved">'+(P 307)+$hours+'<p>Consultations are 30 minutes on Zoom. After a confirmed booking, a Zoom link will be emailed to you.</p><div class="approved-actions">'+$consult+$quote+'</div></div><div class="contact-intro">')}
 if($route -in @('index.html','services.html')){$marker=if($route -eq 'index.html'){'<section id="conversation"'}else{'<section id="conversation"'};$copy=if($route -eq 'index.html'){$b[315]}else{$b[317]};$html=$html.Replace($marker,'<section class="approved-service-summary"><p>'+(E $copy)+'</p><a class="action quiet" href="accounts-billing.html">Explore Accounts &amp; Billing</a></section>'+$marker)}
 Save $route $html
}
$map=[IO.File]::ReadAllText((Join-Path $root 'sitemap.xml'));foreach($route in @($services|ForEach-Object {$_[0]})+@('packages.html','request-a-custom-quote.html')+$routes){$map=$map.Replace('</urlset>','<url><loc>https://www.papertrailusa.com/'+$route+'</loc></url></urlset>')};Save 'sitemap.xml' $map
