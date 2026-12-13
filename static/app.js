(() => {
  const MACEDONIA_CENTER = [41.6086, 21.7453];
  const MACEDONIA_BOUNDS = [
    [40.75, 20.35],
    [42.45, 23.15],
  ];

  const I18N = {
    en: {
      pageTitle: "Amanet — Cultural Heritage Map of Macedonia",
      subtitle: "Living Cultural Heritage Map of Macedonia",
      searchPlaceholder: "Search village, fountain, family, story...",
      modQueue: "Moderator Queue",
      shareHeritage: "Share Heritage",
      categoriesLabel: "Heritage Type:",
      publishedStories: "Published Heritage",
      heritageSuffix: "Heritage",
      villagesLabel: "villages",
      regionLegendTitle: "Regions of Macedonia",
      clearFilters: "Clear filters",
      storyOpen: "Open story",
      jumpToVillage: "Jump to village...",
      pickBannerText: "Click anywhere on the map of Macedonia to set the heritage location pin.",
      offlineNotice: "Offline fallback map active (external map tiles unreachable).",
      submitTitle: "Share a Cultural Heritage Memory",
      submitLead:
        "Upload historical photos, audio stories, or videos of your village, old family, or local landmark. Submissions go to the Moderator Queue before publishing.",
      fieldTitle: "Title *",
      fieldCategory: "Category *",
      fieldRegion: "Region *",
      fieldVillage: "Village / City *",
      fieldEra: "Era / Decade",
      fieldContributor: "Your Name",
      fieldLat: "Latitude *",
      fieldLng: "Longitude *",
      pickOnMap: "Pick on Map",
      fieldDescription: "History & Story *",
      fieldPastNote: "How It Looked in the Past (Optional)",
      uploadMedia: "Attach Photos, Audio, or Video",
      uploadHint:
        "JPG, PNG, WEBP, SVG, MP3, WAV, OGG, MP4, WEBM (up to 60 MB total). Audio and document images are transcribed automatically; uncheck “contains text” for plain photos.",
      cancel: "Cancel",
      submitForReview: "Submit for Moderation",
      placeholderTitle: "e.g., Old Stone Fountain of Dolna Maala",
      placeholderVillage: "e.g., Vevchani, Galichnik, Krushevo",
      placeholderEra: "e.g., 1920s, c. 1895, 1950s",
      placeholderContributor: "e.g., Elena Petrovska",
      placeholderDescription: "Describe the history behind this place, family, or tradition...",
      placeholderPastNote:
        "What changed over the decades? Materials, old names, surrounding houses...",
      modHeading: "Moderator Review Queue",
      modLead: "Verify cultural heritage submissions before they appear publicly on the map.",
      tabPending: "Pending",
      tabApproved: "Approved",
      tabRejected: "Rejected",
      allRegions: "All Macedonia",
      emptyStories:
        "No published heritage entries match these filters yet. Click Share Heritage to add one!",
      noMedia: "No media files attached to this entry yet.",
      contributedBy: "Contributed by",
      coordinatesLabel: "Coordinates",
      pastHeading: "⏳ How it looked in the past",
      loadingSubmissions: "Loading submissions...",
      emptyModPrefix: "No entries in status:",
      byLabel: "By",
      pastNoteLabel: "Past note:",
      modNotePlaceholder: "Optional moderator note...",
      approvePublish: "✓ Approve & Publish",
      rejectBtn: "✕ Reject",
      toastPinned: "Location pinned at",
      toastSubmitted: "Submitted! Your story is now in the Moderator Queue.",
      toastApproved: "Entry approved and published to map!",
      toastRejected: "Entry rejected.",
      fallbackMapTitle: "Map of North Macedonia (Interactive Pin View)",
      statusPending: "PENDING",
      statusApproved: "APPROVED",
      statusRejected: "REJECTED",
      countSingle: "heritage entry",
      countPlural: "heritage entries",
      communityFallback: "Community",
      submittingBtn: "Uploading...",
      networkError: "Could not reach the Amanet server. Make sure server.py is running.",
      addInfoBtn: "+ Add More Info / Media",
      addInfoTitle: "Add More Info & Media to Pin",
      addInfoTargetPrefix: "Adding community memory to:",
      addInfoNoteLabel: "Additional Story or Information *",
      placeholderAddNote: "Share family memories, historical context, or details about this place...",
      additionsHeading: "Community Additions & Memories",
      additionBadgeSingle: "addition",
      additionBadgePlural: "additions",
      noAdditionsYet: "No community additions yet. Know more about this place or family? Add your memory!",
      modAdditionBadge: "Addition to pin:",
      toastAdditionSubmitted: "Thank you! Your addition is now in the Moderator Queue.",
      toastAdditionApproved: "Addition approved and added to the pin!",
      toastAdditionRejected: "Addition rejected.",
      zoomModeLocation: "Location view • Zoom in or click a pin for categories",
      zoomModeCategory: "Category view • Click a category pin for all photos, video & audio",
      locationPinHint: "Click to zoom in & see categories",
      categoryTabAll: "All Media & Stories",
      categoryTabPhotos: "Photos",
      categoryTabAudio: "Audio",
      categoryTabVideo: "Video",
      categoryTabStories: "Stories",
      photosHeading: "All Photos",
      audioHeading: "All Audio Recordings",
      videoHeading: "All Videos",
      storiesHeading: "Stories & History",
      viewCategoryMediaBtn: "View all in this category",
      aiAssistant: "AI Assistant",
      aiAssistantLead:
        "Speak your story or photograph a written document — AI transcribes it and drafts a bilingual entry you can edit.",
      aiAddLead: "Speak your memory or scan a written note — AI turns it into text for this addition.",
      aiRecord: "Record story",
      aiStopRecord: "Stop recording",
      aiRecording: "Recording… tap Stop when you are done.",
      aiAudioFile: "Audio file",
      aiImageFile: "Photo of text",
      aiImageHasText: "Photo contains text → read it",
      aiDraft: "Draft entry",
      aiDrafting: "Drafting the entry…",
      aiTranscribing: "Transcribing audio…",
      aiReading: "Reading the photo…",
      aiSourcePlaceholder:
        "…or type or paste the story here. AI will structure it into a title, description, place, era and category.",
      aiDraftReady: "Draft ready — review the fields before submitting.",
      aiDraftFailed: "AI draft failed:",
      aiNeedText: "Add a recording, a photo of text, or some words first.",
      aiMicDenied: "Microphone access was denied. Use the audio-file button instead.",
      aiMediaAdded: "Recording added to the entry's media.",
      aiWillTranscribe: "transcribed automatically",
      aiContainsText: "contains text → read it",
      aiNarrate: "Listen (AI voice)",
      aiNarrateBusy: "Generating narration…",
      aiReconstruct: "Imagine the past",
      aiReconstructBusy: "Painting the past… (~1 min)",
      aiGeneratedCaption:
        "AI-generated reconstruction — an artistic interpretation, not a historical photograph.",
      aiSemantic: "AI search",
      aiSemanticOn: "Semantic AI search on — results are ranked by meaning.",
      aiSemanticFailed: "AI search is unavailable, showing keyword results.",
      aiTranscript: "Document transcript (AI)",
      aiAudioTranscript: "Audio transcript (AI)",
      aiTranslated: "AI translation added to the entry.",
      aiTranslateBtn: "✨ AI translate",
      aiUnavailable: "AI features are not configured.",
      aiAudioAdded: "Audio transcribed and added to the story.",
      aiOcrAdded: "Text read from the photo and added to the story.",
      uploadHintDetail: "Audio and document photos are transcribed automatically; uncheck “contains text” for plain photos.",
      aiUseInStory: "Use in story",
      aiCopiedToStory: "Text copied to History & Story.",
      aiReadNow: "Read text",
      aiTranscribeNow: "Transcribe",
      aiTranscribedDone: "Transcribed",
      aiReadingDone: "Text read",
      aiLangMk: "Macedonian (mk)",
      aiLangEn: "English (en)",
      aiLangAuto: "Auto-detect",
      publishDirectLabel:
        "Publish directly to the map & save to archive files (uncheck to send to Moderator Queue)",
      savePublishBtn: "Save & Publish to Map",
      toastPublishedDirect: "Saved to archive files and published on the map!",
      toastAdditionPublishedDirect: "Saved to archive files and added to the pin!",
    },
    mk: {
      pageTitle: "Аманет — Карта на културното наследство на Македонија",
      subtitle: "Жива карта на културното наследство на Македонија",
      searchPlaceholder: "Пребарај село, чешма, семејство, приказна...",
      modQueue: "Модерација",
      shareHeritage: "Сподели спомен",
      categoriesLabel: "Категорија:",
      publishedStories: "Објавени записи",
      heritageSuffix: "регион",
      villagesLabel: "села",
      regionLegendTitle: "Региони на Македонија",
      clearFilters: "Исчисти филтри",
      storyOpen: "Отвори приказна",
      jumpToVillage: "Избери село...",
      pickBannerText: "Кликнете на картата на Македонија за да ја означите локацијата.",
      offlineNotice: "Активна е резервна офлајн карта (мапите од интернет не се достапни).",
      submitTitle: "Сподели спомен од културното наследство",
      submitLead:
        "Прикачете стари фотографии, аудио сведоштва или видеа за вашето село, семејство или стара чешма. Записите прво ги прегледува модератор.",
      fieldTitle: "Наслов *",
      fieldCategory: "Категорија *",
      fieldRegion: "Регион *",
      fieldVillage: "Село / Град *",
      fieldEra: "Период / Деценија",
      fieldContributor: "Ваше име",
      fieldLat: "Географска ширина *",
      fieldLng: "Географска должина *",
      pickOnMap: "Избери на карта",
      fieldDescription: "Историја и приказна *",
      fieldPastNote: "Како изгледало во минатото (опционално)",
      uploadMedia: "Прикачи фотографии, аудио или видео",
      uploadHint:
        "JPG, PNG, WEBP, SVG, MP3, WAV, OGG, MP4, WEBM (до 60 MB вкупно). Аудиото и документите се препишуваат автоматски; отштиклирајте „содржи текст“ за обични фотографии.",
      cancel: "Откажи",
      submitForReview: "Испрати на модерација",
      placeholderTitle: "пр., Старата камена чешма во Долно Маало",
      placeholderVillage: "пр., Вевчани, Галичник, Крушево",
      placeholderEra: "пр., 1920-ти, околу 1895, 1950-ти",
      placeholderContributor: "пр., Елена Петровска",
      placeholderDescription: "Опишете ја историјата зад ова место, семејство или традиција...",
      placeholderPastNote:
        "Што се променило низ децениите? Материјали, стари имиња, околни куќи...",
      modHeading: "Ред за модерација",
      modLead: "Прегледајте и одобрете ги пристигнатите записи пред објавување на картата.",
      tabPending: "На чекање",
      tabApproved: "Одобрени",
      tabRejected: "Одбиени",
      allRegions: "Цела Македонија",
      emptyStories:
        "Нема објавени записи за овие филтри. Кликнете „Сподели спомен“ за да додадете нов!",
      noMedia: "Сè уште нема прикачени фотографии, аудио или видео за овој запис.",
      contributedBy: "Споделил",
      coordinatesLabel: "Координати",
      pastHeading: "⏳ Како изгледало во минатото",
      loadingSubmissions: "Се вчитуваат записите...",
      emptyModPrefix: "Нема записи во статус:",
      byLabel: "Од",
      pastNoteLabel: "Белешка за минатото:",
      modNotePlaceholder: "Опционална белешка од модератор...",
      approvePublish: "✓ Одобри и објави",
      rejectBtn: "✕ Одбиј",
      toastPinned: "Локацијата е поставена на",
      toastSubmitted: "Испратено! Вашиот запис е во редот за модерација.",
      toastApproved: "Записот е одобрен и објавен на картата!",
      toastRejected: "Записот е одбиен.",
      fallbackMapTitle: "Карта на Македонија (интерактивен преглед)",
      statusPending: "НА ЧЕКАЊЕ",
      statusApproved: "ОДОБРЕНО",
      statusRejected: "ОДБИЕНО",
      countSingle: "запис за наследство",
      countPlural: "записи за наследство",
      communityFallback: "Заедница",
      submittingBtn: "Се испраќа...",
      networkError: "Нема врска со серверот. Проверете дали server.py е вклучен.",
      addInfoBtn: "+ Додај информации / медиуми",
      addInfoTitle: "Додај информации и медиуми на постоечка точка",
      addInfoTargetPrefix: "Додавање спомен кон:",
      addInfoNoteLabel: "Дополнителна приказна или информација *",
      placeholderAddNote: "Споделете семејни сеќавања, историски контекст или детали за ова место...",
      additionsHeading: "Дополнителни сеќавања и материјали од заедницата",
      additionBadgeSingle: "додаток",
      additionBadgePlural: "додатоци",
      noAdditionsYet: "Сè уште нема дополнувања. Знаете повеќе за ова место или семејство? Додадете спомен!",
      modAdditionBadge: "Додаток кон точка:",
      toastAdditionSubmitted: "Благодариме! Вашиот додаток е испратен на модерација.",
      toastAdditionApproved: "Додатокот е одобрен и прикажан на точката!",
      toastAdditionRejected: "Додатокот е одбиен.",
      zoomModeLocation: "Приказ по локација • Зумирај или кликни точка за категории",
      zoomModeCategory: "Приказ по категории • Кликни категорија за сите слики, видеа и аудио",
      locationPinHint: "Кликни за зум и категории",
      categoryTabAll: "Сите медиуми и приказни",
      categoryTabPhotos: "Фотографии",
      categoryTabAudio: "Аудио",
      categoryTabVideo: "Видеа",
      categoryTabStories: "Приказни",
      photosHeading: "Сите фотографии",
      audioHeading: "Сите аудио записи",
      videoHeading: "Сите видеа",
      storiesHeading: "Приказни и историја",
      viewCategoryMediaBtn: "Види сè во оваа категорија",
      aiAssistant: "AI асистент",
      aiAssistantLead:
        "Раскажете ја приказната или фотографирајте стар документ — AI ќе го препише и ќе подготви двојазичен запис што можете да го уредите.",
      aiAddLead: "Раскажете го споменот или скенирајте белешка — AI ќе го претвори во текст за овој додаток.",
      aiRecord: "Сними приказна",
      aiStopRecord: "Запри снимање",
      aiRecording: "Се снима… притиснете Запри кога ќе завршите.",
      aiAudioFile: "Аудио запис",
      aiImageFile: "Фотографија од текст",
      aiImageHasText: "Фотографијата содржи текст → прочитај",
      aiDraft: "Подготви запис",
      aiDrafting: "Се подготвува записот…",
      aiTranscribing: "Се препишува аудиото…",
      aiReading: "Се чита фотографијата…",
      aiSourcePlaceholder:
        "…или напишете ја приказната овде. AI ќе ја среди во наслов, опис, место, период и категорија.",
      aiDraftReady: "Записот е подготвен — прегледајте ги полињата пред да го испратите.",
      aiDraftFailed: "AI записот не успеа:",
      aiNeedText: "Најпрво додадете снимка, фотографија од текст или текст.",
      aiMicDenied: "Пристапот до микрофонот е одбиен. Користете го копчето за аудио-датотека.",
      aiMediaAdded: "Снимката е додадена во медиумите на записот.",
      aiWillTranscribe: "се препишува автоматски",
      aiContainsText: "содржи текст → прочитај",
      aiNarrate: "Слушни (AI глас)",
      aiNarrateBusy: "Се создава раскажување…",
      aiReconstruct: "Замисли го минатото",
      aiReconstructBusy: "Се слика минатото… (~1 мин)",
      aiGeneratedCaption:
        "AI-генерирана реконструкција — уметничка интерпретација, не историска фотографија.",
      aiSemantic: "AI пребарување",
      aiSemanticOn: "Семантичко AI пребарување — резултатите се подредени по значење.",
      aiSemanticFailed: "AI пребарувањето не е достапно; прикажани се резултати по клучни зборови.",
      aiTranscript: "Препис на документ (AI)",
      aiAudioTranscript: "Препис на аудио (AI)",
      aiTranslated: "AI преводот е додаден на записот.",
      aiTranslateBtn: "✨ AI превод",
      aiUnavailable: "AI функциите не се конфигурирани.",
      aiAudioAdded: "Аудиото е препишано и додадено во приказната.",
      aiOcrAdded: "Текстот е прочитан од фотографијата и додаден во приказната.",
      uploadHintDetail: "Аудиото и документите се препишуваат автоматски; отштиклирајте „содржи текст“ за обични фотографии.",
      aiUseInStory: "Внеси во приказна",
      aiCopiedToStory: "Текстот е внесен во описот.",
      aiReadNow: "Прочитај текст",
      aiTranscribeNow: "Препиши",
      aiTranscribedDone: "Препишано",
      aiReadingDone: "Прочитан текст",
      aiLangMk: "Македонски (mk)",
      aiLangEn: "Англиски (en)",
      aiLangAuto: "Автоматски",
      publishDirectLabel:
        "Објави директно на картата и зачувај во датотеки (отштиклирајте за редот за модерација)",
      savePublishBtn: "Зачувај и објави на карта",
      toastPublishedDirect: "Зачувано во датотеките и објавено на картата!",
      toastAdditionPublishedDirect: "Зачувано во датотеките и додадено на точката!",
    },
  };

  const CATEGORY_ICONS = {
    fountains: "⛲",
    family: "👪",
    architecture: "🏛️",
    crafts: "🧶",
    audio_oral: "🎙️",
    other: "📍",
  };

  const state = {
    lang: "en",
    region: "all",
    category: "all",
    query: "",
    entries: [],
    stats: { counts: { approved: 0, pending: 0, rejected: 0 }, by_region: {} },
    modStatus: "pending",
    pickingLocation: false,
    leafletMap: null,
    markerLayer: null,
    usingFallbackMap: false,
    semantic: false,
    aiAvailable: false,
    aiError: "",
  };

  const els = {
    brandHomeBtn: document.getElementById("brandHomeBtn"),
    brandLatin: document.getElementById("brandLatin"),
    searchInput: document.getElementById("searchInput"),
    semanticToggle: document.getElementById("semanticToggle"),
    langToggleBtn: document.getElementById("langToggleBtn"),
    moderatorBtn: document.getElementById("moderatorBtn"),
    pendingBadge: document.getElementById("pendingBadge"),
    openSubmitBtn: document.getElementById("openSubmitBtn"),
    categoryChips: document.getElementById("categoryChips"),
    feedHeading: document.getElementById("feedHeading"),
    feedCount: document.getElementById("feedCount"),
    clearFiltersBtn: document.getElementById("clearFiltersBtn"),
    regionSpotlight: document.getElementById("regionSpotlight"),
    regionSpotlightDot: document.getElementById("regionSpotlightDot"),
    regionSpotlightName: document.getElementById("regionSpotlightName"),
    regionSpotlightBlurb: document.getElementById("regionSpotlightBlurb"),
    regionSpotlightVillages: document.getElementById("regionSpotlightVillages"),
    regionLegend: document.getElementById("regionLegend"),
    regionLegendToggle: document.getElementById("regionLegendToggle"),
    regionLegendBody: document.getElementById("regionLegendBody"),
    quickVillageSelect: document.getElementById("quickVillageSelect"),
    storyList: document.getElementById("storyList"),
    pickBanner: document.getElementById("pickBanner"),
    cancelPickBtn: document.getElementById("cancelPickBtn"),
    map: document.getElementById("map"),
    zoomModePill: document.getElementById("zoomModePill"),
    offlineMapNotice: document.getElementById("offlineMapNotice"),
    detailModal: document.getElementById("detailModal"),
    detailBody: document.getElementById("detailBody"),
    modModal: document.getElementById("modModal"),
    modList: document.getElementById("modList"),
    addInfoModal: document.getElementById("addInfoModal"),
    addInfoForm: document.getElementById("addInfoForm"),
    addInfoEntryId: document.getElementById("addInfoEntryId"),
    addInfoTargetLabel: document.getElementById("addInfoTargetLabel"),
    addMediaFilesInput: document.getElementById("addMediaFilesInput"),
    addFilePreviewList: document.getElementById("addFilePreviewList"),
    addInfoFeedback: document.getElementById("addInfoFeedback"),
    addInfoSubmitBtn: document.getElementById("addInfoSubmitBtn"),
    addOcrMedia: document.getElementById("addOcrMedia"),
    addPreTranscripts: document.getElementById("addPreTranscripts"),
    addPublishNow: document.getElementById("addPublishNow"),
    addAiPanel: document.getElementById("addAiPanel"),
    addAiStatus: document.getElementById("addAiStatus"),
    addRecordBtn: document.getElementById("addRecordBtn"),
    addAiAudioInput: document.getElementById("addAiAudioInput"),
    addAiImageInput: document.getElementById("addAiImageInput"),
    addAiImageIsText: document.getElementById("addAiImageIsText"),
    addSpeechLanguage: document.getElementById("addSpeechLanguage"),
    addSpeechLanguageField: document.getElementById("addSpeechLanguageField"),
    submitModal: document.getElementById("submitModal"),
    submitForm: document.getElementById("submitForm"),
    submitCategory: document.getElementById("submitCategory"),
    submitRegion: document.getElementById("submitRegion"),
    submitVillage: document.getElementById("submitVillage"),
    villageSuggestions: document.getElementById("villageSuggestions"),
    submitLat: document.getElementById("submitLat"),
    submitLng: document.getElementById("submitLng"),
    pickOnMapBtn: document.getElementById("pickOnMapBtn"),
    mediaFilesInput: document.getElementById("mediaFilesInput"),
    filePreviewList: document.getElementById("filePreviewList"),
    submitFeedback: document.getElementById("submitFeedback"),
    submitBtn: document.getElementById("submitBtn"),
    submitOcrMedia: document.getElementById("submitOcrMedia"),
    submitPreTranscripts: document.getElementById("submitPreTranscripts"),
    submitPublishNow: document.getElementById("submitPublishNow"),
    submitAiPanel: document.getElementById("submitAiPanel"),
    submitAiStatus: document.getElementById("submitAiStatus"),
    submitAiSource: document.getElementById("submitAiSource"),
    submitRecordBtn: document.getElementById("submitRecordBtn"),
    submitAiAudioInput: document.getElementById("submitAiAudioInput"),
    submitAiImageInput: document.getElementById("submitAiImageInput"),
    submitAiImageIsText: document.getElementById("submitAiImageIsText"),
    submitSpeechLanguage: document.getElementById("submitSpeechLanguage"),
    submitSpeechLanguageField: document.getElementById("submitSpeechLanguageField"),
    submitUseTextBtn: document.getElementById("submitUseTextBtn"),
    submitDraftBtn: document.getElementById("submitDraftBtn"),
    submitTitleMk: document.getElementById("submitTitleMk"),
    submitVillageMk: document.getElementById("submitVillageMk"),
    submitEraMk: document.getElementById("submitEraMk"),
    submitDescriptionMk: document.getElementById("submitDescriptionMk"),
    submitPastNoteMk: document.getElementById("submitPastNoteMk"),
    toast: document.getElementById("toast"),
  };

  function t(key) {
    return I18N[state.lang][key] || I18N.en[key] || key;
  }

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text == null ? "" : String(text);
    return div.innerHTML;
  }

  function getRegionMeta(regionId) {
    return (
      window.AMANET_REGIONS.find((r) => r.id === regionId) || {
        id: regionId,
        nameEn: regionId,
        nameMk: regionId,
        color: "#9f2a2b",
        center: MACEDONIA_CENTER,
        villages: [],
      }
    );
  }

  function regionLabel(regionObj) {
    return state.lang === "mk" ? regionObj.nameMk : regionObj.nameEn;
  }

  function villageLabel(rawVillage, entry) {
    if (state.lang === "mk") {
      if (entry && entry.village_mk) return entry.village_mk;
      for (const r of window.AMANET_REGIONS) {
        const match = r.villages.find(
          (v) => v.name.toLowerCase() === String(rawVillage || "").toLowerCase()
        );
        if (match && match.nameMk) return match.nameMk;
      }
    }
    return rawVillage || "";
  }

  function entryField(entry, field) {
    if (state.lang === "mk" && entry[`${field}_mk`]) {
      return entry[`${field}_mk`];
    }
    return entry[field] || "";
  }

  function mediaCaption(mediaItem) {
    if (state.lang === "mk" && mediaItem.caption_mk) {
      return mediaItem.caption_mk;
    }
    return mediaItem.caption || "";
  }

  function statusLabel(status) {
    if (status === "approved") return t("statusApproved");
    if (status === "rejected") return t("statusRejected");
    return t("statusPending");
  }

  function categoryLabel(catId) {
    const cat = window.AMANET_CATEGORIES.find((c) => c.id === catId);
    if (!cat) return catId;
    return state.lang === "mk" ? cat.labelMk : cat.labelEn;
  }

  function showToast(message) {
    els.toast.textContent = message;
    els.toast.classList.remove("hidden");
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => {
      els.toast.classList.add("hidden");
    }, 3600);
  }

  function openModal(modalId) {
    document.getElementById(modalId).classList.remove("hidden");
  }

  function closeModal(modalId) {
    document.getElementById(modalId).classList.add("hidden");
  }

  function applyLanguage() {
    document.documentElement.lang = state.lang;
    document.title = t("pageTitle");
    if (els.brandLatin) {
      els.brandLatin.classList.toggle("hidden", state.lang === "mk");
    }

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      const val = t(key);
      if (val) el.textContent = val;
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
      const key = el.getAttribute("data-i18n-placeholder");
      const val = t(key);
      if (val) el.setAttribute("placeholder", val);
    });
    els.langToggleBtn.textContent = state.lang === "en" ? "МК" : "EN";

    populateVillageControls();
    renderFilterChips();
    renderStories();
    renderMapMarkers();

    if (els.modModal && !els.modModal.classList.contains("hidden")) {
      loadModeratorList();
    }
  }

  async function fetchJson(url, options) {
    let resp;
    try {
      resp = await fetch(url, options);
    } catch (_networkErr) {
      throw new Error(t("networkError"));
    }
    const text = await resp.text();
    let data = {};
    if (text) {
      try {
        data = JSON.parse(text);
      } catch (_parseErr) {
        if (!resp.ok) {
          throw new Error(`Server error (${resp.status})`);
        }
        throw new Error("Invalid JSON response from server.");
      }
    }
    if (!resp.ok) {
      throw new Error(data.error || `Request failed (${resp.status})`);
    }
    return data;
  }

  // ------------------------------------------------------------------ AI UI
  function setAiStatus(el, message, kind) {
    if (!el) return;
    if (!message) {
      el.textContent = "";
      el.className = "ai-status hidden";
      return;
    }
    el.textContent = message;
    el.className = `ai-status ${kind || "info"}`;
  }

  function updateSemanticToggle() {
    if (!els.semanticToggle) return;
    els.semanticToggle.classList.toggle("active", state.semantic);
    els.semanticToggle.setAttribute("aria-pressed", state.semantic ? "true" : "false");
  }

  function refreshAiUi() {
    const on = state.aiAvailable;
    [els.submitAiPanel, els.addAiPanel].forEach((panel) => {
      if (panel) panel.classList.toggle("hidden", !on);
    });
    if (els.semanticToggle) els.semanticToggle.classList.toggle("hidden", !on);
    if (!on) state.semantic = false;
    updateSemanticToggle();
  }

  async function loadAiStatus() {
    try {
      const data = await fetchJson("/api/ai/status");
      state.aiAvailable = !!data.available;
      state.aiError = data.error || "";
    } catch (err) {
      state.aiAvailable = false;
      state.aiError = err.message;
    }
    refreshAiUi();
  }

  function appendTextarea(el, text) {
    if (!el || !text) return;
    const current = el.value.trim();
    el.value = current ? `${current}\n\n${text.trim()}` : text.trim();
    el.dispatchEvent(new Event("input"));
  }

  function addFilesToInput(input, files) {
    if (!input || !files.length) return;
    const transfer = new DataTransfer();
    Array.from(input.files || []).forEach((file) => transfer.items.add(file));
    files.forEach((file) => {
      const duplicate = Array.from(transfer.files).some(
        (existing) => existing.name === file.name && existing.size === file.size
      );
      if (!duplicate) transfer.items.add(file);
    });
    input.files = transfer.files;
    input.dispatchEvent(new Event("change"));
  }

  function isImageFile(file) {
    return (file.type || "").startsWith("image/") || /\.(jpe?g|png|webp|gif|svg)$/i.test(file.name);
  }

  function isAudioFile(file) {
    return (file.type || "").startsWith("audio/") || /\.(mp3|wav|ogg|m4a|aac|flac|opus)$/i.test(file.name);
  }

  const fileAutoSeen = new WeakMap();
  const modalPreTranscripts = new WeakMap();

  function fileKey(file) {
    return `${file.name}:${file.size}:${file.lastModified || 0}`;
  }

  function getPreTranscriptsMap(listEl) {
    if (!modalPreTranscripts.has(listEl)) modalPreTranscripts.set(listEl, {});
    return modalPreTranscripts.get(listEl);
  }

  function renderMediaPreviews(input, listEl, options = {}) {
    const files = Array.from((input && input.files) || []);
    if (!files.length) {
      listEl.innerHTML = "";
      fileAutoSeen.set(listEl, new Set());
      if (options.transcriptInput) options.transcriptInput.value = "{}";
      return;
    }
    if (!fileAutoSeen.has(listEl)) fileAutoSeen.set(listEl, new Set());
    const seen = fileAutoSeen.get(listEl);
    const prevCheckboxes = new Map();
    Array.from(listEl.querySelectorAll(".ocr-flag-checkbox")).forEach((box) => {
      prevCheckboxes.set(box.getAttribute("data-filename"), box.checked);
    });
    const transcriptsMap = getPreTranscriptsMap(listEl);

    listEl.innerHTML = files
      .map((file, idx) => {
        const mb = (file.size / (1024 * 1024)).toFixed(2);
        const key = fileKey(file);
        const alreadyDone = !!transcriptsMap[file.name];
        let extra = "";
        if (isImageFile(file)) {
          // Default newly added images to checked so transcribable images are read automatically.
          const isChecked = prevCheckboxes.has(file.name)
            ? prevCheckboxes.get(file.name)
            : !seen.has(key);
          const checkedAttr = isChecked ? " checked" : "";
          const actionBtn = state.aiAvailable
            ? `<button type="button" class="btn btn-outline btn-xs preview-ai-btn" data-file-index="${idx}" data-ai-kind="ocr">📄 ${escapeHtml(
                alreadyDone ? t("aiReadingDone") : t("aiReadNow")
              )}</button>`
            : "";
          extra = `<label class="ocr-flag">
            <input type="checkbox" class="ocr-flag-checkbox" data-filename="${escapeHtml(file.name)}"${checkedAttr} />
            <span>${escapeHtml(t("aiContainsText"))}</span>
          </label>${actionBtn}`;
        } else if (isAudioFile(file)) {
          const actionBtn = state.aiAvailable
            ? `<button type="button" class="btn btn-outline btn-xs preview-ai-btn" data-file-index="${idx}" data-ai-kind="transcribe">🎙️ ${escapeHtml(
                alreadyDone ? t("aiTranscribedDone") : t("aiTranscribeNow")
              )}</button>`
            : "";
          extra = `<span class="file-note">🎙️ ${escapeHtml(
            alreadyDone ? t("aiTranscribedDone") : t("aiWillTranscribe")
          )}</span>${actionBtn}`;
        }
        return `<div class="file-row">
          <span class="file-pill">${escapeHtml(file.name)} (${mb} MB)</span>
          ${extra}
        </div>`;
      })
      .join("");

    const runActionForFile = async (file, kind, btn) => {
      const targetTextarea = options.getTarget ? options.getTarget() : null;
      const statusEl = options.statusEl || null;
      if (btn) btn.disabled = true;
      try {
        let text = "";
        if (kind === "ocr") {
          setOcrFlag(listEl, file.name, true);
          text = await ocrFile(file, targetTextarea, statusEl);
        } else {
          const lang = options.getLanguage ? options.getLanguage() : "mk";
          text = await transcribeFile(file, targetTextarea, statusEl, lang);
        }
        if (text) {
          transcriptsMap[file.name] = text;
          if (options.transcriptInput) {
            options.transcriptInput.value = JSON.stringify(transcriptsMap);
          }
          if (options.onTranscribed) options.onTranscribed(text, file);
          if (btn) {
            btn.textContent =
              kind === "ocr" ? `✓ ${t("aiReadingDone")}` : `✓ ${t("aiTranscribedDone")}`;
          }
        }
      } catch (err) {
        if (statusEl) setAiStatus(statusEl, err.message, "error");
        else showToast(err.message);
      } finally {
        if (btn) btn.disabled = false;
      }
    };

    listEl.querySelectorAll(".preview-ai-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const idx = Number(btn.getAttribute("data-file-index"));
        const file = files[idx];
        if (!file) return;
        await runActionForFile(file, btn.getAttribute("data-ai-kind"), btn);
      });
    });

    if (state.aiAvailable && options.autoTranscribe !== false) {
      files.forEach((file, idx) => {
        const key = fileKey(file);
        if (seen.has(key)) return;
        seen.add(key);
        const btn = listEl.querySelector(`.preview-ai-btn[data-file-index="${idx}"]`);
        if (isAudioFile(file)) {
          runActionForFile(file, "transcribe", btn);
        } else if (isImageFile(file)) {
          const box = listEl.querySelector(
            `.ocr-flag-checkbox[data-filename="${CSS.escape(file.name)}"]`
          );
          if (box && box.checked) {
            runActionForFile(file, "ocr", btn);
          }
        }
      });
    }
  }

  function collectOcrFlags(listEl) {
    return Array.from(listEl.querySelectorAll(".ocr-flag-checkbox"))
      .filter((box) => box.checked)
      .map((box) => box.getAttribute("data-filename"));
  }

  function setOcrFlag(listEl, filename, checked) {
    if (!listEl) return;
    Array.from(listEl.querySelectorAll(".ocr-flag-checkbox")).forEach((box) => {
      if (box.getAttribute("data-filename") === filename) box.checked = !!checked;
    });
  }

  function addNoteTextarea() {
    return els.addInfoForm ? els.addInfoForm.elements.namedItem("note") : null;
  }

  async function transcribeFile(file, textarea, statusEl, language = "mk") {
    setAiStatus(statusEl, t("aiTranscribing"), "busy");
    const formData = new FormData();
    formData.append("file", file);
    formData.append("language", language || "mk");
    const data = await fetchJson("/api/ai/transcribe", { method: "POST", body: formData });
    appendTextarea(textarea, data.text);
    setAiStatus(statusEl, "", "ok");
    return data.text;
  }

  async function ocrFile(file, textarea, statusEl) {
    setAiStatus(statusEl, t("aiReading"), "busy");
    const formData = new FormData();
    formData.append("file", file);
    const data = await fetchJson("/api/ai/ocr", { method: "POST", body: formData });
    appendTextarea(textarea, data.text);
    setAiStatus(statusEl, "", "ok");
    return data.text;
  }

  function createVoiceRecorder({ button, statusEl, onFile }) {
    let recorder = null;
    let chunks = [];
    let stream = null;

    const setLabel = (text) => {
      const label = button.querySelector("[data-i18n]");
      if (label) label.textContent = text;
    };

    return async function toggleRecording() {
      if (recorder && recorder.state === "recording") {
        recorder.stop();
        return;
      }
      if (!navigator.mediaDevices || !window.MediaRecorder) {
        setAiStatus(statusEl, t("aiMicDenied"), "error");
        return;
      }
      try {
        stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      } catch (_err) {
        setAiStatus(statusEl, t("aiMicDenied"), "error");
        return;
      }
      const preferred = ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/ogg;codecs=opus"];
      const mimeType = preferred.find((type) => window.MediaRecorder.isTypeSupported(type)) || "";
      try {
        recorder = mimeType ? new MediaRecorder(stream, { mimeType }) : new MediaRecorder(stream);
      } catch (_err) {
        recorder = new MediaRecorder(stream);
      }
      chunks = [];
      recorder.ondataavailable = (event) => {
        if (event.data && event.data.size) chunks.push(event.data);
      };
      recorder.onstop = async () => {
        if (stream) stream.getTracks().forEach((track) => track.stop());
        button.classList.remove("recording");
        setLabel(t("aiRecord"));
        const type = ((recorder && recorder.mimeType) || mimeType || "audio/webm").split(";")[0];
        const ext = type.includes("mp4") ? "m4a" : type.includes("ogg") ? "ogg" : "webm";
        const blob = new Blob(chunks, { type });
        if (!blob.size) {
          setAiStatus(statusEl, t("aiMicDenied"), "error");
          return;
        }
        const file = new File([blob], `voice-story-${Date.now()}.${ext}`, { type });
        try {
          await onFile(file);
        } catch (err) {
          setAiStatus(statusEl, err.message, "error");
        }
      };
      recorder.start();
      button.classList.add("recording");
      setLabel(t("aiStopRecord"));
      setAiStatus(statusEl, t("aiRecording"), "busy");
    };
  }

  function fillSubmitDraft(draft) {
    const form = els.submitForm;
    const set = (name, value) => {
      const field = form.elements.namedItem(name);
      if (field && value != null) field.value = String(value);
    };
    if (draft.title) set("title", draft.title);
    if (draft.village) set("village", draft.village);
    if (draft.era) set("era", draft.era);
    if (draft.category) els.submitCategory.value = draft.category;
    if (draft.description) set("description", draft.description);
    if (draft.past_note) set("past_note", draft.past_note);
    if (draft.region && window.AMANET_REGIONS.some((r) => r.id === draft.region)) {
      els.submitRegion.value = draft.region;
    }
    if (typeof draft.lat === "number" && typeof draft.lng === "number") {
      els.submitLat.value = draft.lat.toFixed(4);
      els.submitLng.value = draft.lng.toFixed(4);
    }
    els.submitTitleMk.value = draft.title_mk || "";
    els.submitVillageMk.value = draft.village_mk || "";
    els.submitEraMk.value = draft.era_mk || "";
    els.submitDescriptionMk.value = draft.description_mk || "";
    els.submitPastNoteMk.value = draft.past_note_mk || "";
  }

  async function runDraft(statusEl) {
    const text = els.submitAiSource.value.trim();
    if (!text) {
      setAiStatus(statusEl, t("aiNeedText"), "error");
      return;
    }
    setAiStatus(statusEl, t("aiDrafting"), "busy");
    try {
      const data = await fetchJson("/api/ai/draft", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
      });
      fillSubmitDraft(data.draft || {});
      setAiStatus(statusEl, t("aiDraftReady"), "ok");
      showToast(t("aiDraftReady"));
    } catch (err) {
      setAiStatus(statusEl, `${t("aiDraftFailed")} ${err.message}`, "error");
    }
  }

  function mediaTranscript(m) {
    if (!m || !m.text_content) return "";
    const heading = m.media_type === "audio" ? t("aiAudioTranscript") : t("aiTranscript");
    return `<details class="media-transcript" open>
      <summary>📄 ${escapeHtml(heading)}</summary>
      <div class="media-transcript-body">${escapeHtml(m.text_content)}</div>
    </details>`;
  }

  async function narrateEntry(entryId, button) {
    const label = button.querySelector("[data-label]");
    const original = label ? label.textContent : "";
    button.disabled = true;
    if (label) label.textContent = t("aiNarrateBusy");
    try {
      const data = await fetchJson("/api/ai/narrate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ entry_id: entryId, lang: state.lang }),
      });
      const extra = document.getElementById("aiExtra");
      if (extra) {
        extra.insertAdjacentHTML(
          "beforeend",
          `<figure class="ai-figure">
            <audio controls autoplay preload="auto" src="${escapeHtml(data.url)}"></audio>
            <figcaption>🎙️ ${escapeHtml(data.caption)}</figcaption>
          </figure>`
        );
      }
    } catch (err) {
      showToast(err.message);
    } finally {
      button.disabled = false;
      if (label) label.textContent = original;
    }
  }

  async function reconstructEntry(entryId, button) {
    const label = button.querySelector("[data-label]");
    const original = label ? label.textContent : "";
    button.disabled = true;
    if (label) label.textContent = t("aiReconstructBusy");
    try {
      const data = await fetchJson("/api/ai/reconstruct", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ entry_id: entryId }),
      });
      const extra = document.getElementById("aiExtra");
      if (extra) {
        extra.insertAdjacentHTML(
          "beforeend",
          `<figure class="ai-figure">
            <img src="${escapeHtml(data.url)}" alt="${escapeHtml(t("aiReconstruct"))}" />
            <figcaption>🎨 ${escapeHtml(data.caption || t("aiGeneratedCaption"))}</figcaption>
          </figure>`
        );
      }
    } catch (err) {
      showToast(err.message);
    } finally {
      button.disabled = false;
      if (label) label.textContent = original;
    }
  }

  async function loadStats() {
    const data = await fetchJson("/api/stats");
    state.stats = data;
    if (els.pendingBadge) {
      els.pendingBadge.textContent = String(data.counts.pending || 0);
    }
  }

  async function loadEntries() {
    const params = new URLSearchParams({ status: "approved" });
    if (state.region !== "all") params.set("region", state.region);
    if (state.category !== "all") params.set("category", state.category);
    const queryText = state.query.trim();
    if (queryText) params.set("q", queryText);

    if (state.semantic && queryText && state.aiAvailable) {
      const semanticParams = new URLSearchParams();
      if (state.region !== "all") semanticParams.set("region", state.region);
      if (state.category !== "all") semanticParams.set("category", state.category);
      semanticParams.set("q", queryText);
      semanticParams.set("limit", "20");
      try {
        const data = await fetchJson(`/api/search?${semanticParams.toString()}`);
        state.entries = data.entries || [];
        renderStories();
        renderMapMarkers();
        return;
      } catch (_err) {
        state.semantic = false;
        updateSemanticToggle();
        showToast(t("aiSemanticFailed"));
      }
    }

    const data = await fetchJson(`/api/entries?${params.toString()}`);
    state.entries = data.entries || [];
    renderStories();
    renderMapMarkers();
  }

  async function refreshAll() {
    await Promise.all([loadStats(), loadEntries()]);
    renderFilterChips();
  }

  function hasActiveFilters() {
    return (
      state.region !== "all" ||
      state.category !== "all" ||
      Boolean(state.query.trim())
    );
  }

  function updateFeedChrome() {
    const reg = state.region === "all" ? null : getRegionMeta(state.region);
    if (els.feedHeading) {
      els.feedHeading.textContent = reg
        ? `${regionLabel(reg)} ${t("heritageSuffix")}`
        : t("publishedStories");
    }

    const visibleVillages = new Set(
      state.entries
        .map((entry) => String(entry.village || "").trim().toLowerCase())
        .filter(Boolean)
    );
    const n = state.entries.length;
    const parts = [`${n} ${n === 1 ? t("countSingle") : t("countPlural")}`];
    if (visibleVillages.size) {
      parts.push(`${visibleVillages.size} ${t("villagesLabel")}`);
    }
    if (els.feedCount) els.feedCount.textContent = parts.join(" • ");
    if (els.clearFiltersBtn) {
      els.clearFiltersBtn.classList.toggle("hidden", !hasActiveFilters());
    }
    renderRegionSpotlight();
  }

  function renderRegionSpotlight() {
    if (!els.regionSpotlight) return;
    if (state.region === "all") {
      els.regionSpotlight.classList.add("hidden");
      return;
    }
    const reg = getRegionMeta(state.region);
    const blurb = state.lang === "mk" ? reg.blurbMk || "" : reg.blurbEn || "";
    els.regionSpotlight.classList.remove("hidden");
    els.regionSpotlight.style.setProperty("--region-color", reg.color);
    if (els.regionSpotlightDot) els.regionSpotlightDot.style.background = reg.color;
    if (els.regionSpotlightName) els.regionSpotlightName.textContent = regionLabel(reg);
    if (els.regionSpotlightBlurb) els.regionSpotlightBlurb.textContent = blurb;
    if (els.regionSpotlightVillages) {
      els.regionSpotlightVillages.innerHTML = (reg.villages || [])
        .map((v) => {
          const vName = state.lang === "mk" ? v.nameMk || v.name : v.name;
          return `<button class="village-jump" type="button" data-lat="${v.lat}" data-lng="${v.lng}" title="${escapeHtml(
            t("jumpToVillage")
          )}">${escapeHtml(vName)}</button>`;
        })
        .join("");
    }
  }

  function renderRegionLegend() {
    if (!els.regionLegendBody) return;
    const totalApproved = state.stats.counts.approved || 0;
    const allButton = `
      <button class="region-legend-item ${state.region === "all" ? "active" : ""}" data-region="all" type="button" aria-pressed="${
        state.region === "all"
      }">
        <span class="region-legend-dot region-legend-dot-all" aria-hidden="true">✦</span>
        <span class="region-legend-name">${escapeHtml(t("allRegions"))}</span>
        <span class="region-legend-count">${totalApproved}</span>
      </button>`;
    const regionButtons = window.AMANET_REGIONS.map((r) => {
      const cnt = state.stats.by_region[r.id] || 0;
      const active = state.region === r.id;
      return `<button class="region-legend-item ${active ? "active" : ""}" data-region="${r.id}" type="button" aria-pressed="${active}">
        <span class="region-legend-dot" style="background:${r.color}" aria-hidden="true"></span>
        <span class="region-legend-name">${escapeHtml(regionLabel(r))}</span>
        <span class="region-legend-count">${cnt}</span>
      </button>`;
    });
    els.regionLegendBody.innerHTML = [allButton, ...regionButtons].join("");
  }

  function renderFilterChips() {
    els.categoryChips.innerHTML = window.AMANET_CATEGORIES.map((c) => {
      const label = state.lang === "mk" ? c.labelMk : c.labelEn;
      const icon = CATEGORY_ICONS[c.id] || "";
      const active = state.category === c.id;
      return `<button class="chip ${active ? "active" : ""}" data-category="${c.id}" type="button" aria-pressed="${active}">
        ${c.id !== "all" ? icon + " " : ""}${escapeHtml(label)}
      </button>`;
    }).join("");

    renderRegionLegend();
    updateFeedChrome();
  }

  function selectRegion(regionId) {
    state.region = regionId;
    if (regionId !== "all" && state.leafletMap && !state.usingFallbackMap) {
      state.leafletMap.flyTo(getRegionMeta(regionId).center, 9, { duration: 0.6 });
    } else if (regionId === "all" && state.leafletMap && !state.usingFallbackMap) {
      state.leafletMap.flyTo(MACEDONIA_CENTER, 8, { duration: 0.6 });
    }
    renderFilterChips();
    loadEntries();
  }

  function clearFilters() {
    state.region = "all";
    state.category = "all";
    state.query = "";
    if (els.searchInput) els.searchInput.value = "";
    if (els.quickVillageSelect) els.quickVillageSelect.value = "";
    if (state.leafletMap && !state.usingFallbackMap) {
      state.leafletMap.flyTo(MACEDONIA_CENTER, 8, { duration: 0.6 });
    }
    renderFilterChips();
    loadEntries();
  }

  function populateVillageControls() {
    const selectedRegion = els.submitRegion.value;
    const selectedCategory = els.submitCategory.value;
    const selectedQuick = els.quickVillageSelect.value;

    els.submitCategory.innerHTML = window.AMANET_CATEGORIES.filter((c) => c.id !== "all")
      .map(
        (c) =>
          `<option value="${c.id}">${escapeHtml(
            state.lang === "mk" ? c.labelMk : c.labelEn
          )}</option>`
      )
      .join("");
    if (selectedCategory) els.submitCategory.value = selectedCategory;

    els.submitRegion.innerHTML = window.AMANET_REGIONS.map(
      (r) => `<option value="${r.id}">${escapeHtml(regionLabel(r))}</option>`
    ).join("");
    if (selectedRegion) els.submitRegion.value = selectedRegion;

    const options = [`<option value="">${escapeHtml(t("jumpToVillage"))}</option>`];
    const datalist = [];
    window.AMANET_REGIONS.forEach((r) => {
      r.villages.forEach((v) => {
        const vName = state.lang === "mk" ? v.nameMk || v.name : v.name;
        options.push(
          `<option value="${v.lat},${v.lng},${r.id}">${escapeHtml(vName)} (${escapeHtml(
            regionLabel(r)
          )})</option>`
        );
        datalist.push(`<option value="${escapeHtml(vName)}">`);
      });
    });
    els.quickVillageSelect.innerHTML = options.join("");
    if (selectedQuick) els.quickVillageSelect.value = selectedQuick;
    els.villageSuggestions.innerHTML = datalist.join("");
  }

  function summarizeMediaTypes(media) {
    const counts = { image: 0, audio: 0, video: 0 };
    (media || []).forEach((m) => {
      if (counts[m.media_type] !== undefined) counts[m.media_type] += 1;
    });
    const parts = [];
    if (counts.image) parts.push(`📷 ${counts.image}`);
    if (counts.audio) parts.push(`🎙️ ${counts.audio}`);
    if (counts.video) parts.push(`🎬 ${counts.video}`);
    return parts;
  }

  function renderStories() {
    updateFeedChrome();
    const n = state.entries.length;

    if (n === 0) {
      const actions = [];
      if (hasActiveFilters()) {
        actions.push(
          `<button class="btn btn-outline btn-small" type="button" data-clear-filters>${escapeHtml(
            t("clearFilters")
          )}</button>`
        );
      }
      actions.push(
        `<button class="btn btn-primary btn-small" type="button" data-open-submit>+ ${escapeHtml(
          t("shareHeritage")
        )}</button>`
      );
      els.storyList.innerHTML = `
        <div class="empty-state">
          <div class="empty-icon" aria-hidden="true">🧭</div>
          <p class="muted">${escapeHtml(t("emptyStories"))}</p>
          <div class="empty-actions">${actions.join("")}</div>
        </div>
      `;
      return;
    }

    els.storyList.innerHTML = state.entries
      .map((entry) => {
        const reg = getRegionMeta(entry.region);
        const titleText = entryField(entry, "title");
        const descText = entryField(entry, "description");
        const eraText = entryField(entry, "era");
        const vName = villageLabel(entry.village, entry);
        const contributorText =
          entryField(entry, "contributor_name") || t("communityFallback");

        const firstImage =
          (entry.media || []).find((m) => m.media_type === "image") ||
          (entry.additions || [])
            .flatMap((a) => a.media || [])
            .find((m) => m.media_type === "image");
        const icon = CATEGORY_ICONS[entry.category] || "📍";
        const thumbHtml = firstImage
          ? `<img src="${escapeHtml(firstImage.url)}" alt="${escapeHtml(titleText)}" loading="lazy" />`
          : `<span class="story-thumb-icon">${icon}</span>`;
        const allMedia = [
          ...(entry.media || []),
          ...(entry.additions || []).flatMap((a) => a.media || []),
        ];
        const mediaTags = summarizeMediaTypes(allMedia)
          .map((tag) => `<span>${tag}</span>`)
          .join("");
        const addCount = (entry.additions || []).length;
        const addBadge = addCount
          ? `<span class="pill pill-addition">+${addCount} ${escapeHtml(
              addCount === 1 ? t("additionBadgeSingle") : t("additionBadgePlural")
            )}</span>`
          : "";

        return `
          <article
            class="story-card"
            data-entry-id="${entry.id}"
            role="button"
            tabindex="0"
            aria-label="${escapeHtml(`${titleText} — ${t("storyOpen")}`)}"
          >
            <div class="story-thumb">
              ${thumbHtml}
              <span class="story-thumb-badge" title="${escapeHtml(categoryLabel(entry.category))}" aria-hidden="true">${icon}</span>
            </div>
            <div class="story-card-body">
              <div class="story-meta">
                <span class="pill">${escapeHtml(vName)}</span>
                <span class="pill pill-region">
                  <span class="region-dot" style="background:${reg.color}" aria-hidden="true"></span>
                  ${escapeHtml(regionLabel(reg))}
                </span>
                ${eraText ? `<span class="pill pill-era">${escapeHtml(eraText)}</span>` : ""}
                ${addBadge}
              </div>
              <h3>${escapeHtml(titleText)}</h3>
              <p class="story-excerpt">${escapeHtml(descText)}</p>
              <div class="story-footer">
                <span class="story-contributor">${escapeHtml(t("byLabel"))} ${escapeHtml(contributorText)}</span>
                <span class="story-media">${mediaTags}</span>
                <span class="story-open" aria-hidden="true">${escapeHtml(t("storyOpen"))} →</span>
              </div>
            </div>
          </article>
        `;
      })
      .join("");
  }

  function renderMediaGallery(mediaList) {
    if (!mediaList || mediaList.length === 0) {
      return `<p class="muted">${escapeHtml(t("noMedia"))}</p>`;
    }
    return `<div class="media-gallery">
      ${mediaList
        .map((m) => {
          const capText = mediaCaption(m);
          const cap = capText ? `<div class="media-caption">${escapeHtml(capText)}</div>` : "";
          const transcript = mediaTranscript(m);
          if (m.media_type === "image") {
            return `<div class="media-item"><img src="${escapeHtml(m.url)}" alt="${escapeHtml(
              capText || "Heritage photo"
            )}" />${cap}${transcript}</div>`;
          }
          if (m.media_type === "audio") {
            return `<div class="media-item"><audio controls preload="metadata" src="${escapeHtml(
              m.url
            )}"></audio>${cap}${transcript}</div>`;
          }
          if (m.media_type === "video") {
            return `<div class="media-item"><video controls preload="metadata" src="${escapeHtml(
              m.url
            )}"></video>${cap}${transcript}</div>`;
          }
          return "";
        })
        .join("")}
    </div>`;
  }

  function renderAdditionsSection(entry) {
    const additions = entry.additions || [];
    const cardsHtml =
      additions.length === 0
        ? `<p class="muted">${escapeHtml(t("noAdditionsYet"))}</p>`
        : additions
            .map((a) => {
              const contributor = a.contributor_name || t("communityFallback");
              return `
                <div class="addition-card">
                  <div class="addition-card-meta">
                    <strong>${escapeHtml(contributor)}</strong>
                    ${a.era ? `<span class="pill pill-era">${escapeHtml(a.era)}</span>` : ""}
                  </div>
                  ${a.note ? `<p style="margin:4px 0 8px;">${escapeHtml(a.note)}</p>` : ""}
                  ${
                    a.past_note
                      ? `<div class="past-callout">
                          <strong>${escapeHtml(t("pastHeading"))}</strong>
                          <div>${escapeHtml(a.past_note)}</div>
                        </div>`
                      : ""
                  }
                  ${a.media && a.media.length ? renderMediaGallery(a.media) : ""}
                </div>
              `;
            })
            .join("");

    return `
      <div class="additions-section">
        <div class="additions-section-head">
          <h3>${escapeHtml(t("additionsHeading"))} (${additions.length})</h3>
          <button id="openAddInfoBtn" class="btn btn-outline btn-small" data-entry-id="${entry.id}" type="button">
            ${escapeHtml(t("addInfoBtn"))}
          </button>
        </div>
        ${cardsHtml}
      </div>
    `;
  }

  function openAddInfoForEntry(entry) {
    const vName = villageLabel(entry.village, entry);
    const titleText = entryField(entry, "title");
    els.addInfoEntryId.value = String(entry.id);
    els.addInfoTargetLabel.textContent = `${t("addInfoTargetPrefix")} ${vName} — ${titleText}`;
    els.addInfoFeedback.classList.add("hidden");
    els.addInfoForm.reset();
    els.addFilePreviewList.innerHTML = "";
    closeModal("detailModal");
    openModal("addInfoModal");
  }

  const CATEGORY_ZOOM_THRESHOLD = 11;

  function collectEntryMedia(entry) {
    const items = [];
    const storyTitle = entryField(entry, "title");
    const eraText = entryField(entry, "era");
    (entry.media || []).forEach((m) => {
      items.push({ ...m, storyTitle, era: eraText, contributor: entryField(entry, "contributor_name") });
    });
    (entry.additions || []).forEach((a) => {
      (a.media || []).forEach((m) => {
        items.push({
          ...m,
          storyTitle,
          era: a.era || eraText,
          contributor: a.contributor_name || t("communityFallback"),
        });
      });
    });
    return items;
  }

  function groupEntriesByLocation(entries) {
    const groups = [];
    const DIST_THRESHOLD_SQ = 0.025 * 0.025; // ~2.5 km

    entries.forEach((entry) => {
      const vNorm = String(entry.village || "").trim().toLowerCase();
      const vMkNorm = String(entry.village_mk || "").trim().toLowerCase();

      let target = groups.find((g) => {
        if (vNorm && (g.vNorm === vNorm || g.vMkNorm === vNorm)) return true;
        if (vMkNorm && (g.vNorm === vMkNorm || g.vMkNorm === vMkNorm)) return true;
        const dLat = g.lat - entry.lat;
        const dLng = g.lng - entry.lng;
        return dLat * dLat + dLng * dLng <= DIST_THRESHOLD_SQ;
      });

      if (!target) {
        target = {
          lat: entry.lat,
          lng: entry.lng,
          village: entry.village,
          village_mk: entry.village_mk || "",
          region: entry.region,
          vNorm,
          vMkNorm,
          entries: [],
          byCategory: {},
        };
        groups.push(target);
      }

      target.entries.push(entry);
      if (!target.village_mk && entry.village_mk) target.village_mk = entry.village_mk;
      if (!target.vMkNorm && vMkNorm) target.vMkNorm = vMkNorm;

      const count = target.entries.length;
      target.lat = target.entries.reduce((s, e) => s + e.lat, 0) / count;
      target.lng = target.entries.reduce((s, e) => s + e.lng, 0) / count;

      const cat = entry.category || "other";
      if (!target.byCategory[cat]) target.byCategory[cat] = [];
      target.byCategory[cat].push(entry);
    });

    return groups;
  }

  function renderTypedMediaBlock(item) {
    const capText = mediaCaption(item);
    const meta = [item.storyTitle, item.era].filter(Boolean).join(" • ");
    const captionLine = [capText, meta ? `(${meta})` : ""].filter(Boolean).join(" ");
    const capHtml = captionLine ? `<div class="media-caption">${escapeHtml(captionLine)}</div>` : "";
    const transcript = mediaTranscript(item);
    if (item.media_type === "image") {
      return `<div class="media-item"><img src="${escapeHtml(item.url)}" alt="${escapeHtml(
        capText || "Heritage photo"
      )}" loading="lazy" />${capHtml}${transcript}</div>`;
    }
    if (item.media_type === "audio") {
      return `<div class="media-item"><audio controls preload="metadata" src="${escapeHtml(
        item.url
      )}"></audio>${capHtml}${transcript}</div>`;
    }
    if (item.media_type === "video") {
      return `<div class="media-item"><video controls preload="metadata" src="${escapeHtml(
        item.url
      )}"></video>${capHtml}${transcript}</div>`;
    }
    return "";
  }

  function openCategoryDetail(loc, catId, activeTab = "all") {
    const catEntries = loc.byCategory[catId] || [];
    if (catEntries.length === 0) return;

    const reg = getRegionMeta(loc.region);
    const vName = villageLabel(loc.village, { village_mk: loc.village_mk });
    const iconChar = CATEGORY_ICONS[catId] || "📍";
    const allMedia = catEntries.flatMap((e) => collectEntryMedia(e));
    const photos = allMedia.filter((m) => m.media_type === "image");
    const audios = allMedia.filter((m) => m.media_type === "audio");
    const videos = allMedia.filter((m) => m.media_type === "video");

    const photosSection = photos.length
      ? `<h3 class="media-section-title">📷 ${escapeHtml(t("photosHeading"))} (${photos.length})</h3>
         <div class="photo-grid">${photos.map(renderTypedMediaBlock).join("")}</div>`
      : "";
    const audioSection = audios.length
      ? `<h3 class="media-section-title">🎙️ ${escapeHtml(t("audioHeading"))} (${audios.length})</h3>
         <div class="media-gallery">${audios.map(renderTypedMediaBlock).join("")}</div>`
      : "";
    const videoSection = videos.length
      ? `<h3 class="media-section-title">🎬 ${escapeHtml(t("videoHeading"))} (${videos.length})</h3>
         <div class="media-gallery">${videos.map(renderTypedMediaBlock).join("")}</div>`
      : "";

    const storiesSection = `
      <h3 class="media-section-title">📖 ${escapeHtml(t("storiesHeading"))} (${catEntries.length})</h3>
      ${catEntries
        .map((entry) => {
          const titleText = entryField(entry, "title");
          const descText = entryField(entry, "description");
          const pastText = entryField(entry, "past_note");
          const eraText = entryField(entry, "era");
          const contributorText = entryField(entry, "contributor_name") || t("communityFallback");
          return `
            <div class="category-story-block">
              <div class="detail-actions" style="margin-top:0; margin-bottom:6px;">
                <div>
                  <div class="story-meta">
                    ${eraText ? `<span class="pill pill-era">${escapeHtml(eraText)}</span>` : ""}
                    <span class="muted">${escapeHtml(t("byLabel"))} <strong>${escapeHtml(
                      contributorText
                    )}</strong></span>
                  </div>
                  <h4 style="margin:4px 0; font-family:Georgia, serif;">${escapeHtml(titleText)}</h4>
                </div>
                <button class="btn btn-outline btn-small cat-add-info-btn" data-entry-id="${
                  entry.id
                }" type="button">
                  ${escapeHtml(t("addInfoBtn"))}
                </button>
              </div>
              <p style="margin:6px 0;">${escapeHtml(descText)}</p>
              ${
                pastText
                  ? `<div class="past-callout">
                      <strong>${escapeHtml(t("pastHeading"))}</strong>
                      <div>${escapeHtml(pastText)}</div>
                    </div>`
                  : ""
              }
              ${
                (entry.additions || []).length
                  ? `<div class="muted" style="margin-top:8px;">
                      +${entry.additions.length} ${escapeHtml(
                        entry.additions.length === 1
                          ? t("additionBadgeSingle")
                          : t("additionBadgePlural")
                      )}
                      ${entry.additions
                        .map(
                          (a) =>
                            `<div class="addition-card" style="margin-top:6px;">
                              <div class="addition-card-meta">
                                <strong>${escapeHtml(
                                  a.contributor_name || t("communityFallback")
                                )}</strong>
                                ${
                                  a.era
                                    ? `<span class="pill pill-era">${escapeHtml(a.era)}</span>`
                                    : ""
                                }
                              </div>
                              ${a.note ? `<p style="margin:4px 0;">${escapeHtml(a.note)}</p>` : ""}
                              ${
                                a.past_note
                                  ? `<p class="muted"><strong>${escapeHtml(
                                      t("pastNoteLabel")
                                    )}</strong> ${escapeHtml(a.past_note)}</p>`
                                  : ""
                              }
                            </div>`
                        )
                        .join("")}
                    </div>`
                  : ""
              }
            </div>
          `;
        })
        .join("")}
    `;

    let bodyHtml = "";
    if (activeTab === "photos") bodyHtml = photosSection || `<p class="muted">${escapeHtml(t("noMedia"))}</p>`;
    else if (activeTab === "audio") bodyHtml = audioSection || `<p class="muted">${escapeHtml(t("noMedia"))}</p>`;
    else if (activeTab === "video") bodyHtml = videoSection || `<p class="muted">${escapeHtml(t("noMedia"))}</p>`;
    else if (activeTab === "stories") bodyHtml = storiesSection;
    else bodyHtml = `${photosSection}${audioSection}${videoSection}${storiesSection}`;

    els.detailBody.innerHTML = `
      <div class="detail-header">
        <div class="story-meta">
          <span class="pill">${escapeHtml(vName)}</span>
          <span class="pill">${escapeHtml(regionLabel(reg))}</span>
          <span class="pill">${iconChar} ${escapeHtml(categoryLabel(catId))}</span>
        </div>
        <h2 id="detailTitle">${escapeHtml(vName)} — ${escapeHtml(categoryLabel(catId))}</h2>
        <p class="muted">
          ${catEntries.length} ${escapeHtml(
            catEntries.length === 1 ? t("countSingle") : t("countPlural")
          )}
          • 📷 ${photos.length} • 🎙️ ${audios.length} • 🎬 ${videos.length}
        </p>
      </div>
      <div class="category-tabs">
        <button class="category-tab ${activeTab === "all" ? "active" : ""}" data-cat-tab="all" type="button">
          ${escapeHtml(t("categoryTabAll"))}
        </button>
        <button class="category-tab ${activeTab === "photos" ? "active" : ""}" data-cat-tab="photos" type="button">
          📷 ${escapeHtml(t("categoryTabPhotos"))} (${photos.length})
        </button>
        <button class="category-tab ${activeTab === "audio" ? "active" : ""}" data-cat-tab="audio" type="button">
          🎙️ ${escapeHtml(t("categoryTabAudio"))} (${audios.length})
        </button>
        <button class="category-tab ${activeTab === "video" ? "active" : ""}" data-cat-tab="video" type="button">
          🎬 ${escapeHtml(t("categoryTabVideo"))} (${videos.length})
        </button>
        <button class="category-tab ${activeTab === "stories" ? "active" : ""}" data-cat-tab="stories" type="button">
          📖 ${escapeHtml(t("categoryTabStories"))} (${catEntries.length})
        </button>
      </div>
      <div>${bodyHtml}</div>
    `;

    els.detailBody.querySelectorAll("[data-cat-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        openCategoryDetail(loc, catId, btn.getAttribute("data-cat-tab"));
      });
    });

    els.detailBody.querySelectorAll(".cat-add-info-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const eid = Number(btn.getAttribute("data-entry-id"));
        const entry = state.entries.find((item) => item.id === eid);
        if (entry) openAddInfoForEntry(entry);
      });
    });

    openModal("detailModal");
  }

  function openEntryDetail(entryId) {
    const entry = state.entries.find((e) => e.id === entryId);
    if (!entry) return;
    const reg = getRegionMeta(entry.region);
    const titleText = entryField(entry, "title");
    const descText = entryField(entry, "description");
    const pastText = entryField(entry, "past_note");
    const eraText = entryField(entry, "era");
    const contributorText = entryField(entry, "contributor_name") || t("communityFallback");
    const vName = villageLabel(entry.village, entry);

    els.detailBody.innerHTML = `
      <div class="detail-header">
        <div class="story-meta">
          <span class="pill">${escapeHtml(vName)}</span>
          <span class="pill">${escapeHtml(regionLabel(reg))}</span>
          <span class="pill">${escapeHtml(categoryLabel(entry.category))}</span>
          ${eraText ? `<span class="pill pill-era">${escapeHtml(eraText)}</span>` : ""}
        </div>
        <h2 id="detailTitle">${escapeHtml(titleText)}</h2>
        <div class="detail-actions">
          <p class="muted">
            ${escapeHtml(t("contributedBy"))} <strong>${escapeHtml(contributorText)}</strong>
            • ${escapeHtml(t("coordinatesLabel"))}: ${entry.lat.toFixed(4)}, ${entry.lng.toFixed(4)}
          </p>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button id="viewCategoryAllBtn" class="btn btn-outline btn-small" type="button">
              ${escapeHtml(t("viewCategoryMediaBtn"))}
            </button>
            <button id="headerAddInfoBtn" class="btn btn-primary btn-small" data-entry-id="${entry.id}" type="button">
              ${escapeHtml(t("addInfoBtn"))}
            </button>
            ${
              state.aiAvailable
                ? `<button id="aiNarrateBtn" class="btn btn-outline btn-small ai-btn" type="button">
                     <span aria-hidden="true">🔊</span> <span data-label>${escapeHtml(t("aiNarrate"))}</span>
                   </button>
                   <button id="aiReconstructBtn" class="btn btn-outline btn-small ai-btn" type="button">
                     <span aria-hidden="true">🎨</span> <span data-label>${escapeHtml(t("aiReconstruct"))}</span>
                   </button>`
                : ""
            }
          </div>
        </div>
      </div>
      ${renderMediaGallery(entry.media)}
      <div id="aiExtra" class="ai-extra"></div>
      <p class="detail-story">${escapeHtml(descText)}</p>
      ${
        pastText
          ? `<div class="past-callout">
              <strong>${escapeHtml(t("pastHeading"))}</strong>
              <div>${escapeHtml(pastText)}</div>
            </div>`
          : ""
      }
      ${renderAdditionsSection(entry)}
    `;
    const onAddClick = () => openAddInfoForEntry(entry);
    const headerBtn = document.getElementById("headerAddInfoBtn");
    const sectionBtn = document.getElementById("openAddInfoBtn");
    const viewCatBtn = document.getElementById("viewCategoryAllBtn");
    if (headerBtn) headerBtn.addEventListener("click", onAddClick);
    if (sectionBtn) sectionBtn.addEventListener("click", onAddClick);
    const narrateBtn = document.getElementById("aiNarrateBtn");
    if (narrateBtn) narrateBtn.addEventListener("click", () => narrateEntry(entry.id, narrateBtn));
    const reconstructBtn = document.getElementById("aiReconstructBtn");
    if (reconstructBtn) {
      reconstructBtn.addEventListener("click", () => reconstructEntry(entry.id, reconstructBtn));
    }
    if (viewCatBtn) {
      viewCatBtn.addEventListener("click", () => {
        const groups = groupEntriesByLocation(state.entries);
        const loc = groups.find((g) => g.entries.some((e) => e.id === entry.id));
        if (loc) openCategoryDetail(loc, entry.category || "other");
      });
    }

    openModal("detailModal");
  }

  function focusOnEntry(entry) {
    if (state.leafletMap && !state.usingFallbackMap) {
      state.leafletMap.flyTo([entry.lat, entry.lng], 12, { duration: 0.7 });
    }
    openEntryDetail(entry.id);
  }

  function updateZoomModeIndicator() {
    if (!els.zoomModePill) return;
    const zoom = state.leafletMap ? state.leafletMap.getZoom() : 8;
    const isCatMode = !state.usingFallbackMap && zoom >= CATEGORY_ZOOM_THRESHOLD;
    els.zoomModePill.textContent = isCatMode ? t("zoomModeCategory") : t("zoomModeLocation");
  }

  function initMap() {
    if (typeof window.L !== "undefined") {
      const map = L.map("map", {
        center: MACEDONIA_CENTER,
        zoom: 8,
        minZoom: 7,
        maxZoom: 17,
        maxBounds: MACEDONIA_BOUNDS,
        maxBoundsViscosity: 0.6,
      });

      L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        attribution: "&copy; OpenStreetMap contributors",
        maxZoom: 18,
      }).addTo(map);

      const layer = L.layerGroup();
      layer.addTo(map);

      map.on("zoomend", () => {
        updateZoomModeIndicator();
        renderMapMarkers();
      });

      map.on("click", (evt) => {
        if (!state.pickingLocation) return;
        const { lat, lng } = evt.latlng;
        applyPickedCoordinates(lat, lng);
      });

      state.leafletMap = map;
      state.markerLayer = layer;
      updateZoomModeIndicator();
    } else {
      state.usingFallbackMap = true;
      els.offlineMapNotice.classList.remove("hidden");
      updateZoomModeIndicator();
      renderFallbackSvgMap();
    }
  }

  function nearestRegionId(lat, lng) {
    let best = window.AMANET_REGIONS[0].id;
    let bestDist = Infinity;
    window.AMANET_REGIONS.forEach((r) => {
      const dLat = r.center[0] - lat;
      const dLng = r.center[1] - lng;
      const d = dLat * dLat + dLng * dLng;
      if (d < bestDist) {
        bestDist = d;
        best = r.id;
      }
    });
    return best;
  }

  function applyPickedCoordinates(lat, lng) {
    els.submitLat.value = lat.toFixed(4);
    els.submitLng.value = lng.toFixed(4);
    els.submitRegion.value = nearestRegionId(lat, lng);
    setPickingMode(false);
    openModal("submitModal");
    showToast(`${t("toastPinned")} ${lat.toFixed(4)}, ${lng.toFixed(4)}`);
  }

  function setPickingMode(active) {
    state.pickingLocation = active;
    els.pickBanner.classList.toggle("hidden", !active);
    els.map.style.cursor = active ? "crosshair" : "";
  }

  function renderMapMarkers() {
    updateZoomModeIndicator();
    if (state.usingFallbackMap) {
      renderFallbackSvgMap();
      return;
    }
    if (!state.markerLayer || !state.leafletMap) return;
    state.markerLayer.clearLayers();

    const zoom = state.leafletMap.getZoom();
    const locationGroups = groupEntriesByLocation(state.entries);

    if (zoom < CATEGORY_ZOOM_THRESHOLD) {
      // Overview zoom: single pin per location
      locationGroups.forEach((loc) => {
        const reg = getRegionMeta(loc.region);
        const vName = villageLabel(loc.village, { village_mk: loc.village_mk });
        const catCount = Object.keys(loc.byCategory).length;
        const entryCount = loc.entries.length;
        const locIcon = L.divIcon({
          className: "",
          iconSize: [0, 0],
          iconAnchor: [0, 0],
          html: `<div class="amanet-location-pin">
            <span class="amanet-location-dot" style="background:${reg.color}"></span>
            <span>${escapeHtml(vName)}</span>
            <span class="amanet-location-count">${entryCount}</span>
          </div>`,
        });
        const marker = L.marker([loc.lat, loc.lng], { icon: locIcon });
        marker.bindTooltip(
          `${vName} • ${entryCount} (${catCount} ${
            catCount === 1 ? "category" : "categories"
          }) — ${t("locationPinHint")}`,
          { direction: "top", offset: [0, -14] }
        );
        marker.on("click", () => {
          state.leafletMap.flyTo([loc.lat, loc.lng], 12, { duration: 0.65 });
        });
        state.markerLayer.addLayer(marker);
      });
      return;
    }

    // Zoomed in: one pin representing each category at that location
    locationGroups.forEach((loc) => {
      const reg = getRegionMeta(loc.region);
      const vName = villageLabel(loc.village, { village_mk: loc.village_mk });
      const catIds = Object.keys(loc.byCategory);
      const totalCats = catIds.length;

      catIds.forEach((catId, idx) => {
        const catEntries = loc.byCategory[catId];
        const avgLat = catEntries.reduce((s, e) => s + e.lat, 0) / catEntries.length;
        const avgLng = catEntries.reduce((s, e) => s + e.lng, 0) / catEntries.length;

        let pinLat = avgLat;
        let pinLng = avgLng;
        if (totalCats > 1) {
          const angle = (2 * Math.PI * idx) / totalCats;
          const radius = 0.0045;
          pinLat = loc.lat + radius * Math.sin(angle);
          pinLng = loc.lng + radius * Math.cos(angle);
        }

        const iconChar = CATEGORY_ICONS[catId] || "📍";
        const badgeHtml =
          catEntries.length > 1
            ? `<span class="amanet-pin-badge">${catEntries.length}</span>`
            : "";

        const markerIcon = L.divIcon({
          className: "",
          iconSize: [34, 34],
          iconAnchor: [17, 34],
          html: `<div class="amanet-pin" style="background:${reg.color}"><span>${iconChar}</span>${badgeHtml}</div>`,
        });
        const marker = L.marker([pinLat, pinLng], { icon: markerIcon });
        marker.bindTooltip(
          `${vName} • ${categoryLabel(catId)} (${catEntries.length})`,
          { direction: "top" }
        );
        marker.on("click", () => openCategoryDetail(loc, catId));
        state.markerLayer.addLayer(marker);
      });
    });
  }

  function projectToSvg(lat, lng) {
    const minLng = 20.4;
    const maxLng = 23.05;
    const minLat = 40.82;
    const maxLat = 42.38;
    const x = ((lng - minLng) / (maxLng - minLng)) * 760 + 70;
    const y = ((maxLat - lat) / (maxLat - minLat)) * 460 + 50;
    return { x, y };
  }

  function renderFallbackSvgMap() {
    const pins = state.entries
      .map((entry) => {
        const reg = getRegionMeta(entry.region);
        const { x, y } = projectToSvg(entry.lat, entry.lng);
        const vName = villageLabel(entry.village, entry);
        return `<g class="fallback-pin" data-entry-id="${entry.id}" style="cursor:pointer">
          <circle cx="${x}" cy="${y}" r="11" fill="${reg.color}" stroke="#fff" stroke-width="2.5"/>
          <text x="${x}" y="${y - 16}" text-anchor="middle" font-size="12" fill="#2b2118" font-weight="600">${escapeHtml(
            vName
          )}</text>
        </g>`;
      })
      .join("");

    els.map.innerHTML = `
      <svg id="fallbackSvg" class="svg-fallback-map" viewBox="0 0 900 560" preserveAspectRatio="xMidYMid meet">
        <image href="/static/amanet-logo.png" x="18" y="12" width="44" height="44" />
        <path d="M130,210 L210,120 L380,80 L570,95 L750,150 L820,250 L790,390 L660,460 L470,480 L280,505 L145,425 L105,315 Z"
              fill="#dfd1b4" stroke="#9f2a2b" stroke-width="3" />
        <text x="450" y="34" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="#4b3523">
          ${escapeHtml(t("fallbackMapTitle"))}
        </text>
        ${pins}
      </svg>
    `;

    els.map.querySelectorAll(".fallback-pin").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.stopPropagation();
        openEntryDetail(Number(el.getAttribute("data-entry-id")));
      });
    });

    const svg = document.getElementById("fallbackSvg");
    if (svg) {
      svg.addEventListener("click", (e) => {
        if (!state.pickingLocation) return;
        const rect = svg.getBoundingClientRect();
        const sx = ((e.clientX - rect.left) / rect.width) * 900;
        const sy = ((e.clientY - rect.top) / rect.height) * 560;
        const lng = ((sx - 70) / 760) * (23.05 - 20.4) + 20.4;
        const lat = 42.38 - ((sy - 50) / 460) * (42.38 - 40.82);
        applyPickedCoordinates(
          Math.max(40.82, Math.min(42.38, lat)),
          Math.max(20.4, Math.min(23.05, lng))
        );
      });
    }
  }

  async function loadModeratorList() {
    els.modList.innerHTML = `<p class="muted">${escapeHtml(t("loadingSubmissions"))}</p>`;
    const [entriesData, additionsData] = await Promise.all([
      fetchJson(`/api/entries?status=${encodeURIComponent(state.modStatus)}`),
      fetchJson(`/api/additions?status=${encodeURIComponent(state.modStatus)}`),
    ]);
    const items = entriesData.entries || [];
    const additions = additionsData.additions || [];
    if (items.length === 0 && additions.length === 0) {
      els.modList.innerHTML = `<p class="muted">${escapeHtml(t("emptyModPrefix"))} ${escapeHtml(
        statusLabel(state.modStatus)
      )}</p>`;
      return;
    }

    const entryCards = items
      .map((entry) => {
        const reg = getRegionMeta(entry.region);
        const vName = villageLabel(entry.village, entry);
        const titleText = entryField(entry, "title");
        const descText = entryField(entry, "description");
        const pastText = entryField(entry, "past_note");
        const eraText = entryField(entry, "era");
        const contributorText = entryField(entry, "contributor_name") || t("communityFallback");

        return `
          <div class="mod-card" data-mod-kind="entry" data-mod-id="${entry.id}">
            <div class="mod-card-head">
              <div>
                <div class="story-meta">
                  <span class="pill">${escapeHtml(vName)}</span>
                  <span class="pill">${escapeHtml(regionLabel(reg))}</span>
                  <span class="pill">${escapeHtml(statusLabel(entry.status))}</span>
                  ${eraText ? `<span class="pill pill-era">${escapeHtml(eraText)}</span>` : ""}
                </div>
                <h3 style="margin:6px 0 4px; font-family: Georgia, serif;">${escapeHtml(titleText)}</h3>
                <p class="muted">${escapeHtml(t("byLabel"))} ${escapeHtml(contributorText)} • (${entry.lat.toFixed(
                  4
                )}, ${entry.lng.toFixed(4)})</p>
              </div>
            </div>
            <p style="margin:10px 0 8px;">${escapeHtml(descText)}</p>
            ${
              pastText
                ? `<p class="muted" style="margin-bottom:8px;"><strong>${escapeHtml(
                    t("pastNoteLabel")
                  )}</strong> ${escapeHtml(pastText)}</p>`
                : ""
            }
            ${renderMediaGallery(entry.media)}
            <div class="mod-actions">
              <input
                type="text"
                class="mod-note-input"
                placeholder="${escapeHtml(t("modNotePlaceholder"))}"
                value="${escapeHtml(entry.moderator_note || "")}"
              />
              ${
                state.aiAvailable
                  ? `<button class="btn btn-outline btn-small" data-kind="entry" data-action="ai-enrich" data-id="${entry.id}" type="button">${escapeHtml(
                      t("aiTranslateBtn")
                    )}</button>`
                  : ""
              }
              ${
                entry.status !== "approved"
                  ? `<button class="btn btn-approve" data-kind="entry" data-action="approve" data-id="${entry.id}" type="button">${escapeHtml(
                      t("approvePublish")
                    )}</button>`
                  : ""
              }
              ${
                entry.status !== "rejected"
                  ? `<button class="btn btn-reject" data-kind="entry" data-action="reject" data-id="${entry.id}" type="button">${escapeHtml(
                      t("rejectBtn")
                    )}</button>`
                  : ""
              }
            </div>
          </div>
        `;
      })
      .join("");

    const additionCards = additions
      .map((add) => {
        const reg = getRegionMeta(add.entry_region);
        const vName = villageLabel(add.entry_village, { village_mk: add.entry_village_mk });
        const parentTitle =
          state.lang === "mk" && add.entry_title_mk ? add.entry_title_mk : add.entry_title;
        const contributorText = add.contributor_name || t("communityFallback");

        return `
          <div class="mod-card" data-mod-kind="addition" data-mod-id="${add.id}">
            <div class="mod-card-head">
              <div>
                <div class="story-meta">
                  <span class="pill pill-addition">${escapeHtml(t("modAdditionBadge"))} ${escapeHtml(
                    parentTitle
                  )}</span>
                  <span class="pill">${escapeHtml(vName)}</span>
                  <span class="pill">${escapeHtml(regionLabel(reg))}</span>
                  <span class="pill">${escapeHtml(statusLabel(add.status))}</span>
                  ${add.era ? `<span class="pill pill-era">${escapeHtml(add.era)}</span>` : ""}
                </div>
                <p class="muted" style="margin-top:6px;">${escapeHtml(t("byLabel"))} ${escapeHtml(
                  contributorText
                )}</p>
              </div>
            </div>
            ${add.note ? `<p style="margin:10px 0 8px;">${escapeHtml(add.note)}</p>` : ""}
            ${
              add.past_note
                ? `<p class="muted" style="margin-bottom:8px;"><strong>${escapeHtml(
                    t("pastNoteLabel")
                  )}</strong> ${escapeHtml(add.past_note)}</p>`
                : ""
            }
            ${renderMediaGallery(add.media)}
            <div class="mod-actions">
              <input
                type="text"
                class="mod-note-input"
                placeholder="${escapeHtml(t("modNotePlaceholder"))}"
                value="${escapeHtml(add.moderator_note || "")}"
              />
              ${
                add.status !== "approved"
                  ? `<button class="btn btn-approve" data-kind="addition" data-action="approve" data-id="${add.id}" type="button">${escapeHtml(
                      t("approvePublish")
                    )}</button>`
                  : ""
              }
              ${
                add.status !== "rejected"
                  ? `<button class="btn btn-reject" data-kind="addition" data-action="reject" data-id="${add.id}" type="button">${escapeHtml(
                      t("rejectBtn")
                    )}</button>`
                  : ""
              }
            </div>
          </div>
        `;
      })
      .join("");

    els.modList.innerHTML = additionCards + entryCards;
  }

  async function handleModerationAction(kind, itemId, action, note) {
    const endpoint =
      kind === "addition"
        ? `/api/additions/${itemId}/moderate`
        : `/api/entries/${itemId}/moderate`;
    await fetchJson(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action, moderator_note: note }),
    });
    if (kind === "addition") {
      showToast(action === "approve" ? t("toastAdditionApproved") : t("toastAdditionRejected"));
    } else {
      showToast(action === "approve" ? t("toastApproved") : t("toastRejected"));
    }
    await Promise.all([loadModeratorList(), refreshAll()]);
  }

  function wireEvents() {
    if (els.brandHomeBtn) {
      els.brandHomeBtn.addEventListener("click", () => {
        clearFilters();
      });
    }

    els.langToggleBtn.addEventListener("click", () => {
      state.lang = state.lang === "en" ? "mk" : "en";
      applyLanguage();
    });

    let searchTimer = null;
    els.searchInput.addEventListener("input", () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        state.query = els.searchInput.value;
        loadEntries();
      }, 200);
    });

    if (els.semanticToggle) {
      els.semanticToggle.addEventListener("click", () => {
        if (!state.aiAvailable) return;
        state.semantic = !state.semantic;
        updateSemanticToggle();
        showToast(state.semantic ? t("aiSemanticOn") : "");
        loadEntries();
      });
    }

    if (els.regionLegendBody) {
      els.regionLegendBody.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-region]");
        if (!btn) return;
        selectRegion(btn.getAttribute("data-region"));
      });
    }

    if (els.regionLegendToggle) {
      els.regionLegendToggle.addEventListener("click", () => {
        const expanded = els.regionLegendToggle.getAttribute("aria-expanded") === "true";
        els.regionLegendToggle.setAttribute("aria-expanded", String(!expanded));
        if (els.regionLegend) els.regionLegend.classList.toggle("collapsed", expanded);
      });
    }

    if (els.clearFiltersBtn) {
      els.clearFiltersBtn.addEventListener("click", clearFilters);
    }

    if (els.regionSpotlightVillages) {
      els.regionSpotlightVillages.addEventListener("click", (e) => {
        const btn = e.target.closest(".village-jump");
        if (!btn) return;
        const lat = Number(btn.getAttribute("data-lat"));
        const lng = Number(btn.getAttribute("data-lng"));
        if (state.leafletMap && !state.usingFallbackMap) {
          state.leafletMap.flyTo([lat, lng], 12, { duration: 0.7 });
        }
      });
    }

    els.categoryChips.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-category]");
      if (!btn) return;
      state.category = btn.getAttribute("data-category");
      renderFilterChips();
      loadEntries();
    });

    els.quickVillageSelect.addEventListener("change", () => {
      const val = els.quickVillageSelect.value;
      if (!val) return;
      const [latStr, lngStr, regId] = val.split(",");
      if (state.leafletMap && !state.usingFallbackMap) {
        state.leafletMap.flyTo([Number(latStr), Number(lngStr)], 12, { duration: 0.7 });
      }
      selectRegion(regId);
    });

    els.storyList.addEventListener("click", (e) => {
      if (e.target.closest("[data-clear-filters]")) {
        clearFilters();
        return;
      }
      if (e.target.closest("[data-open-submit]")) {
        els.submitFeedback.classList.add("hidden");
        openModal("submitModal");
        return;
      }
      const card = e.target.closest("[data-entry-id]");
      if (!card) return;
      const id = Number(card.getAttribute("data-entry-id"));
      const entry = state.entries.find((item) => item.id === id);
      if (entry) focusOnEntry(entry);
    });

    els.storyList.addEventListener("keydown", (e) => {
      if (e.key !== "Enter" && e.key !== " ") return;
      const card = e.target.closest("[data-entry-id]");
      if (!card || e.target !== card) return;
      e.preventDefault();
      card.click();
    });

    document.addEventListener("click", (e) => {
      const closeTarget = e.target.closest("[data-close]");
      if (closeTarget) {
        closeModal(closeTarget.getAttribute("data-close"));
      }
    });

    els.openSubmitBtn.addEventListener("click", () => {
      els.submitFeedback.classList.add("hidden");
      openModal("submitModal");
    });

    els.submitVillage.addEventListener("change", () => {
      const typed = els.submitVillage.value.trim().toLowerCase();
      for (const reg of window.AMANET_REGIONS) {
        const found = reg.villages.find(
          (v) =>
            v.name.toLowerCase() === typed ||
            (v.nameMk && v.nameMk.toLowerCase() === typed)
        );
        if (found) {
          els.submitRegion.value = reg.id;
          els.submitLat.value = found.lat.toFixed(4);
          els.submitLng.value = found.lng.toFixed(4);
          break;
        }
      }
    });

    els.pickOnMapBtn.addEventListener("click", () => {
      closeModal("submitModal");
      setPickingMode(true);
    });

    els.cancelPickBtn.addEventListener("click", () => {
      setPickingMode(false);
      openModal("submitModal");
    });

    const syncSubmitBtnLabel = () => {
      const direct = !els.submitPublishNow || els.submitPublishNow.checked;
      els.submitBtn.textContent = direct ? t("savePublishBtn") : t("submitForReview");
    };
    if (els.submitPublishNow) {
      els.submitPublishNow.addEventListener("change", syncSubmitBtnLabel);
    }

    const syncAddBtnLabel = () => {
      const direct = !els.addPublishNow || els.addPublishNow.checked;
      els.addInfoSubmitBtn.textContent = direct ? t("savePublishBtn") : t("submitForReview");
    };
    if (els.addPublishNow) {
      els.addPublishNow.addEventListener("change", syncAddBtnLabel);
    }

    els.mediaFilesInput.addEventListener("change", () => {
      renderMediaPreviews(els.mediaFilesInput, els.filePreviewList, {
        getTarget: () => els.submitAiSource,
        statusEl: els.submitAiStatus,
        getLanguage: () => (els.submitSpeechLanguage ? els.submitSpeechLanguage.value : "mk"),
        transcriptInput: els.submitPreTranscripts,
        onTranscribed: (text) => {
          const descField = els.submitForm ? els.submitForm.elements.namedItem("description") : null;
          if (descField && !descField.value.trim()) {
            descField.value = text;
          }
        },
      });
    });

    els.submitForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      els.submitFeedback.classList.add("hidden");
      const direct = !els.submitPublishNow || els.submitPublishNow.checked;
      els.submitBtn.disabled = true;
      els.submitBtn.textContent = t("submittingBtn");

      try {
        els.submitOcrMedia.value = JSON.stringify(collectOcrFlags(els.filePreviewList));
        if (els.submitPreTranscripts) {
          els.submitPreTranscripts.value = JSON.stringify(
            getPreTranscriptsMap(els.filePreviewList)
          );
        }
        if (els.submitSpeechLanguageField && els.submitSpeechLanguage) {
          els.submitSpeechLanguageField.value = els.submitSpeechLanguage.value || "mk";
        }
        const formData = new FormData(els.submitForm);
        const result = await fetchJson("/api/entries", {
          method: "POST",
          body: formData,
        });
        els.submitForm.reset();
        if (els.submitPublishNow) els.submitPublishNow.checked = true;
        modalPreTranscripts.delete(els.filePreviewList);
        fileAutoSeen.delete(els.filePreviewList);
        els.filePreviewList.innerHTML = "";
        els.submitLat.value = "41.6086";
        els.submitLng.value = "21.7453";
        els.submitAiSource.value = "";
        if (els.submitPreTranscripts) els.submitPreTranscripts.value = "{}";
        setAiStatus(els.submitAiStatus, "", "ok");
        closeModal("submitModal");

        const entry = result.entry;
        if (entry && entry.status === "approved") {
          showToast(t("toastPublishedDirect"));
          await refreshAll();
          focusOnEntry(entry);
        } else {
          showToast(t("toastSubmitted"));
          await loadStats();
        }
        const ai = result.ai || {};
        if (ai.transcribed || ai.ocr) {
          setTimeout(() => {
            showToast(
              [ai.ocr ? t("aiOcrAdded") : "", ai.transcribed ? t("aiAudioAdded") : ""]
                .filter(Boolean)
                .join(" ")
            );
          }, 2200);
        } else if ((ai.warnings || []).length) {
          setTimeout(() => showToast(ai.warnings[0]), 2200);
        }
      } catch (err) {
        els.submitFeedback.textContent = err.message;
        els.submitFeedback.className = "form-feedback error";
        els.submitFeedback.scrollIntoView({ behavior: "smooth", block: "nearest" });
      } finally {
        els.submitBtn.disabled = false;
        syncSubmitBtnLabel();
      }
    });

    els.addMediaFilesInput.addEventListener("change", () => {
      renderMediaPreviews(els.addMediaFilesInput, els.addFilePreviewList, {
        getTarget: addNoteTextarea,
        statusEl: els.addAiStatus,
        getLanguage: () => (els.addSpeechLanguage ? els.addSpeechLanguage.value : "mk"),
        transcriptInput: els.addPreTranscripts,
      });
    });

    els.addInfoForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      els.addInfoFeedback.classList.add("hidden");
      const entryId = els.addInfoEntryId.value;
      const direct = !els.addPublishNow || els.addPublishNow.checked;
      els.addInfoSubmitBtn.disabled = true;
      els.addInfoSubmitBtn.textContent = t("submittingBtn");

      try {
        if (els.addOcrMedia) {
          els.addOcrMedia.value = JSON.stringify(collectOcrFlags(els.addFilePreviewList));
        }
        if (els.addPreTranscripts) {
          els.addPreTranscripts.value = JSON.stringify(
            getPreTranscriptsMap(els.addFilePreviewList)
          );
        }
        if (els.addSpeechLanguageField && els.addSpeechLanguage) {
          els.addSpeechLanguageField.value = els.addSpeechLanguage.value || "mk";
        }
        const formData = new FormData(els.addInfoForm);
        const result = await fetchJson(`/api/entries/${entryId}/additions`, {
          method: "POST",
          body: formData,
        });
        els.addInfoForm.reset();
        if (els.addPublishNow) els.addPublishNow.checked = true;
        modalPreTranscripts.delete(els.addFilePreviewList);
        fileAutoSeen.delete(els.addFilePreviewList);
        els.addFilePreviewList.innerHTML = "";
        if (els.addPreTranscripts) els.addPreTranscripts.value = "{}";
        setAiStatus(els.addAiStatus, "", "ok");
        closeModal("addInfoModal");
        if (result.addition && result.addition.status === "approved") {
          showToast(t("toastAdditionPublishedDirect"));
          await refreshAll();
        } else {
          showToast(t("toastAdditionSubmitted"));
          await loadStats();
        }
      } catch (err) {
        els.addInfoFeedback.textContent = err.message;
        els.addInfoFeedback.className = "form-feedback error";
        els.addInfoFeedback.scrollIntoView({ behavior: "smooth", block: "nearest" });
      } finally {
        els.addInfoSubmitBtn.disabled = false;
        syncAddBtnLabel();
      }
    });

    // ------------------------------------------------ AI assistant wiring
    const submitRecorderToggle = createVoiceRecorder({
      button: els.submitRecordBtn,
      statusEl: els.submitAiStatus,
      onFile: async (file) => {
        addFilesToInput(els.mediaFilesInput, [file]);
        showToast(t("aiMediaAdded"));
      },
    });
    if (els.submitRecordBtn) {
      els.submitRecordBtn.addEventListener("click", submitRecorderToggle);
    }

    if (els.submitAiAudioInput) {
      els.submitAiAudioInput.addEventListener("change", () => {
        const file = els.submitAiAudioInput.files[0];
        if (!file) return;
        addFilesToInput(els.mediaFilesInput, [file]);
        els.submitAiAudioInput.value = "";
      });
    }

    if (els.submitAiImageInput) {
      els.submitAiImageInput.addEventListener("change", () => {
        const file = els.submitAiImageInput.files[0];
        if (!file) return;
        const isText = !els.submitAiImageIsText || els.submitAiImageIsText.checked;
        if (!isText) {
          if (!fileAutoSeen.has(els.filePreviewList)) {
            fileAutoSeen.set(els.filePreviewList, new Set());
          }
          fileAutoSeen.get(els.filePreviewList).add(fileKey(file));
        }
        addFilesToInput(els.mediaFilesInput, [file]);
        els.submitAiImageInput.value = "";
        setOcrFlag(els.filePreviewList, file.name, isText);
        if (!isText) {
          setAiStatus(els.submitAiStatus, "", "ok");
        }
      });
    }

    if (els.submitUseTextBtn) {
      els.submitUseTextBtn.addEventListener("click", () => {
        const text = els.submitAiSource ? els.submitAiSource.value.trim() : "";
        if (!text) {
          setAiStatus(els.submitAiStatus, t("aiNeedText"), "error");
          return;
        }
        const descField = els.submitForm ? els.submitForm.elements.namedItem("description") : null;
        appendTextarea(descField, text);
        setAiStatus(els.submitAiStatus, t("aiCopiedToStory"), "ok");
      });
    }

    if (els.submitDraftBtn) {
      els.submitDraftBtn.addEventListener("click", () => runDraft(els.submitAiStatus));
    }

    const addRecorderToggle = createVoiceRecorder({
      button: els.addRecordBtn,
      statusEl: els.addAiStatus,
      onFile: async (file) => {
        addFilesToInput(els.addMediaFilesInput, [file]);
      },
    });
    if (els.addRecordBtn) {
      els.addRecordBtn.addEventListener("click", addRecorderToggle);
    }

    if (els.addAiAudioInput) {
      els.addAiAudioInput.addEventListener("change", () => {
        const file = els.addAiAudioInput.files[0];
        if (!file) return;
        addFilesToInput(els.addMediaFilesInput, [file]);
        els.addAiAudioInput.value = "";
      });
    }

    if (els.addAiImageInput) {
      els.addAiImageInput.addEventListener("change", () => {
        const file = els.addAiImageInput.files[0];
        if (!file) return;
        const isText = !els.addAiImageIsText || els.addAiImageIsText.checked;
        if (!isText) {
          if (!fileAutoSeen.has(els.addFilePreviewList)) {
            fileAutoSeen.set(els.addFilePreviewList, new Set());
          }
          fileAutoSeen.get(els.addFilePreviewList).add(fileKey(file));
        }
        addFilesToInput(els.addMediaFilesInput, [file]);
        els.addAiImageInput.value = "";
        setOcrFlag(els.addFilePreviewList, file.name, isText);
      });
    }

    els.moderatorBtn.addEventListener("click", async () => {
      openModal("modModal");
      await loadModeratorList();
    });

    document.querySelectorAll(".mod-tab").forEach((tab) => {
      tab.addEventListener("click", async () => {
        document.querySelectorAll(".mod-tab").forEach((tEl) => tEl.classList.remove("active"));
        tab.classList.add("active");
        state.modStatus = tab.getAttribute("data-mod-status");
        await loadModeratorList();
      });
    });

    els.modList.addEventListener("click", async (e) => {
      const btn = e.target.closest("[data-action]");
      if (!btn) return;
      const card = btn.closest(".mod-card");
      const noteInput = card ? card.querySelector(".mod-note-input") : null;
      const itemId = Number(btn.getAttribute("data-id"));
      const kind = btn.getAttribute("data-kind") || "entry";
      const action = btn.getAttribute("data-action");
      btn.disabled = true;
      if (action === "ai-enrich") {
        try {
          await fetchJson(`/api/entries/${itemId}/ai-enrich`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: "{}",
          });
          showToast(t("aiTranslated"));
          await loadModeratorList();
        } catch (err) {
          showToast(err.message);
          btn.disabled = false;
        }
        return;
      }
      try {
        await handleModerationAction(kind, itemId, action, noteInput ? noteInput.value : "");
      } catch (err) {
        showToast(err.message);
        btn.disabled = false;
      }
    });
  }

  async function boot() {
    populateVillageControls();
    renderFilterChips();
    initMap();
    wireEvents();
    applyLanguage();
    await loadAiStatus();
    await refreshAll();
  }

  boot();
})();
