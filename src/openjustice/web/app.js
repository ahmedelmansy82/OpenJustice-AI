"use strict";
const $ = id => document.getElementById(id);
const translations = {
  ar: {
    skip:"انتقل إلى المحتوى", language:"English", stage:"نموذج أولي • يعمل محليًا",
    heading:"خطوتك الأولى نحو المساعدة القانونية", intro:"اختر نوع المساعدة التي تبحث عنها. سنقترح جهة بشرية مناسبة للاستفسار، دون أن نطلب اسمك أو بيانات قضيتك.",
    notice:"هذا النموذج للتوضيح فقط، وليس استشارة قانونية أو دليلًا رسميًا.", formTitle:"ما نوع المساعدة التي تحتاجها؟", topicLegend:"اختر نوع المسألة",
    family:"مسألة تتعلق بالأسرة", other:"مسألة أخرى", uncertain:"لست متأكدًا", urgentText:"أواجه خطرًا مباشرًا أو ظرفًا قانونيًا عاجلًا",
    submit:"عرض التوجيه", reset:"البدء من جديد", resultLabel:"توجيه أولي", foot:"مشروع برمجي تجريبي مستقل؛ غير تابع رسميًا لأي جهة حكومية أو دولية. لا تُحفظ اختياراتك بواسطة التطبيق.",
    error:"تعذر عرض التوجيه. حاول مرة أخرى أو استعن بمختص بشري."
  },
  en: {
    skip:"Skip to content", language:"العربية", stage:"Local prototype",
    heading:"Find your first step toward legal assistance", intro:"Choose the type of support you are seeking. This tool suggests a human service to ask, without requiring your name or case details.",
    notice:"Educational demonstration only, not legal advice or an official directory.", formTitle:"What kind of support do you need?", topicLegend:"Select a topic",
    family:"A family-related matter", other:"Another legal matter", uncertain:"I'm not sure", urgentText:"I face immediate danger or an urgent legal concern",
    submit:"Show guidance", reset:"Start again", resultLabel:"Initial guidance", foot:"Independent experimental project; not an official government or international organization service. The app does not retain your selections.",
    error:"Guidance could not be displayed. Try again or contact a qualified human professional."
  }
};
let language = "ar";
let requestId = 0;
const form = $("navigator");
function clearResult() {
  requestId += 1;
  $("result").hidden = true;
  $("error").hidden = true;
  $("resultTitle").textContent = "";
  $("summary").textContent = "";
  $("steps").replaceChildren();
  $("source").removeAttribute("href");
  $("source").textContent = "";
  $("source").hidden = true;
  $("resultNotice").textContent = "";
  $("submit").disabled = false;
}
function updateLanguage() {
  document.documentElement.lang = language;
  document.documentElement.dir = language === "ar" ? "rtl" : "ltr";
  document.title = language === "ar" ? "OpenJustice AI | المساعدة القانونية" : "OpenJustice AI | Legal assistance";
  for (const [id, value] of Object.entries(translations[language])) {
    $(id).textContent = value;
  }
  $("language").lang = language === "ar" ? "en" : "ar";
}
$("language").addEventListener("click", () => {
  clearResult();
  language = language === "ar" ? "en" : "ar";
  updateLanguage();
});
form.addEventListener("reset", clearResult);
form.addEventListener("change", clearResult);
form.addEventListener("submit", async event => {
  event.preventDefault();
  clearResult();
  const id = requestId;
  $("submit").disabled = true;
  try {
    const response = await fetch("/api/navigate", {
      method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({language, topic:form.elements.topic.value, urgent:$("urgent").checked})
    });
    if (!response.ok) throw Error("request");
    const data = await response.json();
    if (id !== requestId) return;
    $("resultTitle").textContent = data.title;
    $("summary").textContent = data.summary;
    for (const step of data.steps) {
      const li = document.createElement("li");
      li.textContent = step;
      $("steps").append(li);
    }
    if (data.source) {
      $("source").href = data.source.url;
      $("source").textContent = data.source.label;
      $("source").hidden = false;
    }
    $("resultNotice").textContent = data.notice;
    $("result").hidden = false;
    $("result").focus();
  } catch (_) {
    if (id === requestId) $("error").hidden = false;
  } finally {
    if (id === requestId) $("submit").disabled = false;
  }
});
updateLanguage();
