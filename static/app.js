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
      langToggleEN: "ENG",
      langToggleMK: "MK",
      searchPlaceholder: "Search village, fountain, family, story...",
      modQueue: "Moderator Queue",
      shareHeritage: "Share Heritage",
      regionsLabel: "Regions:",
      categoriesLabel: "Heritage Type:",
      publishedStories: "Published Heritage",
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
      uploadHint: "JPG, PNG, WEBP, SVG, MP3, WAV, OGG, MP4, WEBM (up to 60 MB total)",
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
    },
    mk: {
      pageTitle: "Аманет — Карта на културното наследство на Македонија",
      subtitle: "Жива карта на културното наследство на Македонија",
      langToggleEN: "ENG",
      langToggleMK: "MK",
      searchPlaceholder: "Пребарај село, чешма, семејство, приказна...",
      modQueue: "Модерација",
      shareHeritage: "Сподели спомен",
      regionsLabel: "Региони:",
      categoriesLabel: "Категорија:",
      publishedStories: "Објавени записи",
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
      uploadHint: "JPG, PNG, WEBP, SVG, MP3, WAV, OGG, MP4, WEBM (до 60 MB вкупно)",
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
  };

  const els = {
    brandLatin: document.getElementById("brandLatin"),
    searchInput: document.getElementById("searchInput"),
    langToggleBtn: document.getElementById("langToggleBtn"),
    moderatorBtn: document.getElementById("moderatorBtn"),
    pendingBadge: document.getElementById("pendingBadge"),
    openSubmitBtn: document.getElementById("openSubmitBtn"),
    regionChips: document.getElementById("regionChips"),
    categoryChips: document.getElementById("categoryChips"),
    feedCount: document.getElementById("feedCount"),
    quickVillageSelect: document.getElementById("quickVillageSelect"),
    storyList: document.getElementById("storyList"),
    pickBanner: document.getElementById("pickBanner"),
    cancelPickBtn: document.getElementById("cancelPickBtn"),
    map: document.getElementById("map"),
    zoomModePill: document.getElementById("zoomModePill"),
    offlineMapNotice: document.getElementById("offlineMapNotice"),
    detailModal: document.getElementById("detailModal"),
    detailBody: document.getElementById("detailBody"),
    addInfoModal: document.getElementById("addInfoModal"),
    addInfoForm: document.getElementById("addInfoForm"),
    addInfoEntryId: document.getElementById("addInfoEntryId"),
    addInfoTargetLabel: document.getElementById("addInfoTargetLabel"),
    addMediaFilesInput: document.getElementById("addMediaFilesInput"),
    addFilePreviewList: document.getElementById("addFilePreviewList"),
    addInfoFeedback: document.getElementById("addInfoFeedback"),
    addInfoSubmitBtn: document.getElementById("addInfoSubmitBtn"),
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
    modModal: document.getElementById("modModal"),
    modList: document.getElementById("modList"),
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
    const langText = state.lang === "en" ? t("langToggleMK") : t("langToggleEN");
    els.langToggleBtn.innerHTML = `<span data-i18n="langToggle">Lang:</span> <span class="lang-label">${langText}</span>`;

    populateVillageControls();
    renderFilterChips();
    renderStories();
    renderMapMarkers();

    if (!els.modModal.classList.contains("hidden")) {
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

  async function loadStats() {
    const data = await fetchJson("/api/stats");
    state.stats = data;
    els.pendingBadge.textContent = String(data.counts.pending || 0);
  }

  async function loadEntries() {
    const params = new URLSearchParams({ status: "approved" });
    if (state.region !== "all") params.set("region", state.region);
    if (state.category !== "all") params.set("category", state.category);
    if (state.query.trim()) params.set("q", state.query.trim());

    const data = await fetchJson(`/api/entries?${params.toString()}`);
    state.entries = data.entries || [];
    renderStories();
    renderMapMarkers();
  }

  async function refreshAll() {
    await Promise.all([loadStats(), loadEntries()]);
    renderFilterChips();
  }

  function renderFilterChips() {
    const allRegionsLabel = t("allRegions");
    const totalApproved = state.stats.counts.approved || 0;

    const regionButtons = [
      `<button class="chip ${state.region === "all" ? "active" : ""}" data-region="all" type="button">
        ${escapeHtml(allRegionsLabel)} <span class="chip-count">(${totalApproved})</span>
      </button>`,
      ...window.AMANET_REGIONS.map((r) => {
        const cnt = state.stats.by_region[r.id] || 0;
        return `<button class="chip ${state.region === r.id ? "active" : ""}" data-region="${r.id}" type="button">
          ${escapeHtml(regionLabel(r))} <span class="chip-count">(${cnt})</span>
        </button>`;
      }),
    ];
    els.regionChips.innerHTML = regionButtons.join("");

    els.categoryChips.innerHTML = window.AMANET_CATEGORIES.map((c) => {
      const label = state.lang === "mk" ? c.labelMk : c.labelEn;
      const icon = CATEGORY_ICONS[c.id] || "";
      return `<button class="chip ${state.category === c.id ? "active" : ""}" data-category="${c.id}" type="button">
        ${c.id !== "all" ? icon + " " : ""}${escapeHtml(label)}
      </button>`;
    }).join("");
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
    const n = state.entries.length;
    els.feedCount.textContent = `${n} ${n === 1 ? t("countSingle") : t("countPlural")}`;

    if (n === 0) {
      els.storyList.innerHTML = `
        <div class="muted" style="padding: 20px; text-align: center;">
          ${escapeHtml(t("emptyStories"))}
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

        const firstImage =
          (entry.media || []).find((m) => m.media_type === "image") ||
          (entry.additions || [])
            .flatMap((a) => a.media || [])
            .find((m) => m.media_type === "image");
        const icon = CATEGORY_ICONS[entry.category] || "📍";
        const thumbHtml = firstImage
          ? `<img src="${escapeHtml(firstImage.url)}" alt="${escapeHtml(titleText)}" loading="lazy" />`
          : `<span>${icon}</span>`;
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
          <article class="story-card" data-entry-id="${entry.id}">
            <div class="story-thumb">${thumbHtml}</div>
            <div>
              <div class="story-meta">
                <span class="pill">${escapeHtml(vName)}</span>
                <span class="pill">${escapeHtml(regionLabel(reg))}</span>
                ${eraText ? `<span class="pill pill-era">${escapeHtml(eraText)}</span>` : ""}
                ${addBadge}
              </div>
              <h3>${escapeHtml(titleText)}</h3>
              <p class="story-excerpt">${escapeHtml(descText)}</p>
              ${mediaTags ? `<div class="media-tags">${mediaTags}</div>` : ""}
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
          if (m.media_type === "image") {
            return `<div class="media-item"><img src="${escapeHtml(m.url)}" alt="${escapeHtml(
              capText || "Heritage photo"
            )}" />${cap}</div>`;
          }
          if (m.media_type === "audio") {
            return `<div class="media-item"><audio controls preload="metadata" src="${escapeHtml(
              m.url
            )}"></audio>${cap}</div>`;
          }
          if (m.media_type === "video") {
            return `<div class="media-item"><video controls preload="metadata" src="${escapeHtml(
              m.url
            )}"></video>${cap}</div>`;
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
              const contributor = entryField(a, "contributor_name") || t("communityFallback");
              const era = entryField(a, "era");
              const note = entryField(a, "note");
              const pastNote = entryField(a, "past_note");
              return `
                <div class="addition-card">
                  <div class="addition-card-meta">
                    <strong>${escapeHtml(contributor)}</strong>
                    ${era ? `<span class="pill pill-era">${escapeHtml(era)}</span>` : ""}
                  </div>
                  ${note ? `<p style="margin:4px 0 8px;">${escapeHtml(note)}</p>` : ""}
                  ${
                    pastNote
                      ? `<div class="past-callout">
                          <strong>${escapeHtml(t("pastHeading"))}</strong>
                          <div>${escapeHtml(pastNote)}</div>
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
          era: entryField(a, "era") || eraText,
          contributor: entryField(a, "contributor_name") || t("communityFallback"),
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
    if (item.media_type === "image") {
      return `<div class="media-item"><img src="${escapeHtml(item.url)}" alt="${escapeHtml(
        capText || "Heritage photo"
      )}" loading="lazy" />${capHtml}</div>`;
    }
    if (item.media_type === "audio") {
      return `<div class="media-item"><audio controls preload="metadata" src="${escapeHtml(
        item.url
      )}"></audio>${capHtml}</div>`;
    }
    if (item.media_type === "video") {
      return `<div class="media-item"><video controls preload="metadata" src="${escapeHtml(
        item.url
      )}"></video>${capHtml}</div>`;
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
                        .map((a) => {
                          const era = entryField(a, "era");
                          const note = entryField(a, "note");
                          const pastNote = entryField(a, "past_note");
                          return `<div class="addition-card" style="margin-top:6px;">
                              <div class="addition-card-meta">
                                <strong>${escapeHtml(
                                  entryField(a, "contributor_name") || t("communityFallback")
                                )}</strong>
                                ${
                                  era
                                    ? `<span class="pill pill-era">${escapeHtml(era)}</span>`
                                    : ""
                                }
                              </div>
                              ${note ? `<p style="margin:4px 0;">${escapeHtml(note)}</p>` : ""}
                              ${
                                pastNote
                                  ? `<p class="muted"><strong>${escapeHtml(
                                      t("pastNoteLabel")
                                    )}</strong> ${escapeHtml(pastNote)}</p>`
                                  : ""
                              }
                            </div>`;
                        })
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
          </div>
        </div>
      </div>
      ${renderMediaGallery(entry.media)}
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
        const marker = L.marker([loc.lat, loc.lng], { icon: locIcon, title: vName });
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

    // Zoomed in: one pin representing each category at that location. The
    // pins are fanned out in screen space (not geographic degrees) so they
    // keep the same comfortable spacing at every zoom level.
    const projectPoint = (latlng) => state.leafletMap.project(latlng, zoom);
    const unprojectPoint = (point) => state.leafletMap.unproject(point, zoom);

    locationGroups.forEach((loc) => {
      const reg = getRegionMeta(loc.region);
      const vName = villageLabel(loc.village, { village_mk: loc.village_mk });
      const catIds = Object.keys(loc.byCategory);
      const totalCats = catIds.length;
      const centerPoint = projectPoint([loc.lat, loc.lng]);
      const radiusPx = totalCats > 1 ? Math.max(44, 26 + totalCats * 4) : 0;

      catIds.forEach((catId, idx) => {
        const catEntries = loc.byCategory[catId];
        const avgLat = catEntries.reduce((s, e) => s + e.lat, 0) / catEntries.length;
        const avgLng = catEntries.reduce((s, e) => s + e.lng, 0) / catEntries.length;

        let pinLat = avgLat;
        let pinLng = avgLng;
        if (totalCats > 1) {
          const angle = (2 * Math.PI * idx) / totalCats - Math.PI / 2;
          const pinPoint = L.point(
            centerPoint.x + radiusPx * Math.cos(angle),
            centerPoint.y + radiusPx * Math.sin(angle)
          );
          const pinLatLng = unprojectPoint(pinPoint);
          pinLat = pinLatLng.lat;
          pinLng = pinLatLng.lng;
        }

        const iconChar = CATEGORY_ICONS[catId] || "📍";
        const badgeHtml =
          catEntries.length > 1
            ? `<span class="amanet-pin-badge">${catEntries.length}</span>`
            : "";

        const mediaTotals = { image: 0, audio: 0, video: 0 };
        catEntries.forEach((entry) => {
          collectEntryMedia(entry).forEach((m) => {
            if (mediaTotals[m.media_type] !== undefined) mediaTotals[m.media_type] += 1;
          });
        });
        const mediaSummary = [
          mediaTotals.image ? `📷 ${mediaTotals.image}` : "",
          mediaTotals.audio ? `🎙️ ${mediaTotals.audio}` : "",
          mediaTotals.video ? `🎬 ${mediaTotals.video}` : "",
        ]
          .filter(Boolean)
          .join(" • ");
        const storyWord = catEntries.length === 1 ? t("countSingle") : t("countPlural");

        const markerIcon = L.divIcon({
          className: "",
          iconSize: [34, 34],
          iconAnchor: [17, 34],
          html: `<div class="amanet-pin" style="background:${reg.color}"><span>${iconChar}</span>${badgeHtml}</div>`,
        });
        const marker = L.marker([pinLat, pinLng], {
          icon: markerIcon,
          title: `${vName} — ${categoryLabel(catId)}`,
        });
        marker.bindTooltip(
          `${vName} • ${categoryLabel(catId)} — ${catEntries.length} ${storyWord}${
            mediaSummary ? ` • ${mediaSummary}` : ""
          }`,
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
        const contributorText = entryField(add, "contributor_name") || t("communityFallback");
        const additionEra = entryField(add, "era");
        const additionNote = entryField(add, "note");
        const additionPastNote = entryField(add, "past_note");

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
                  ${additionEra ? `<span class="pill pill-era">${escapeHtml(additionEra)}</span>` : ""}
                </div>
                <p class="muted" style="margin-top:6px;">${escapeHtml(t("byLabel"))} ${escapeHtml(
                  contributorText
                )}</p>
              </div>
            </div>
            ${additionNote ? `<p style="margin:10px 0 8px;">${escapeHtml(additionNote)}</p>` : ""}
            ${
              additionPastNote
                ? `<p class="muted" style="margin-bottom:8px;"><strong>${escapeHtml(
                    t("pastNoteLabel")
                  )}</strong> ${escapeHtml(additionPastNote)}</p>`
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

    els.regionChips.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-region]");
      if (!btn) return;
      state.region = btn.getAttribute("data-region");
      if (state.region !== "all" && state.leafletMap && !state.usingFallbackMap) {
        const reg = getRegionMeta(state.region);
        state.leafletMap.flyTo(reg.center, 9, { duration: 0.6 });
      } else if (state.region === "all" && state.leafletMap && !state.usingFallbackMap) {
        state.leafletMap.flyTo(MACEDONIA_CENTER, 8, { duration: 0.6 });
      }
      renderFilterChips();
      loadEntries();
    });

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
      state.region = regId;
      renderFilterChips();
      loadEntries();
    });

    els.storyList.addEventListener("click", (e) => {
      const card = e.target.closest("[data-entry-id]");
      if (!card) return;
      const id = Number(card.getAttribute("data-entry-id"));
      const entry = state.entries.find((item) => item.id === id);
      if (entry) focusOnEntry(entry);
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

    els.mediaFilesInput.addEventListener("change", () => {
      const files = Array.from(els.mediaFilesInput.files || []);
      if (files.length === 0) {
        els.filePreviewList.innerHTML = "";
        return;
      }
      els.filePreviewList.innerHTML = files
        .map((f) => {
          const mb = (f.size / (1024 * 1024)).toFixed(2);
          return `<span class="file-pill">${escapeHtml(f.name)} (${mb} MB)</span>`;
        })
        .join("");
    });

    els.submitForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      els.submitFeedback.classList.add("hidden");
      const originalLabel = t("submitForReview");
      els.submitBtn.disabled = true;
      els.submitBtn.textContent = t("submittingBtn");

      try {
        const formData = new FormData(els.submitForm);
        await fetchJson("/api/entries", {
          method: "POST",
          body: formData,
        });
        els.submitForm.reset();
        els.filePreviewList.innerHTML = "";
        els.submitLat.value = "41.6086";
        els.submitLng.value = "21.7453";
        closeModal("submitModal");
        showToast(t("toastSubmitted"));
        await loadStats();
      } catch (err) {
        els.submitFeedback.textContent = err.message;
        els.submitFeedback.className = "form-feedback error";
        els.submitFeedback.scrollIntoView({ behavior: "smooth", block: "nearest" });
      } finally {
        els.submitBtn.disabled = false;
        els.submitBtn.textContent = originalLabel;
      }
    });

    els.addMediaFilesInput.addEventListener("change", () => {
      const files = Array.from(els.addMediaFilesInput.files || []);
      if (files.length === 0) {
        els.addFilePreviewList.innerHTML = "";
        return;
      }
      els.addFilePreviewList.innerHTML = files
        .map((f) => {
          const mb = (f.size / (1024 * 1024)).toFixed(2);
          return `<span class="file-pill">${escapeHtml(f.name)} (${mb} MB)</span>`;
        })
        .join("");
    });

    els.addInfoForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      els.addInfoFeedback.classList.add("hidden");
      const entryId = els.addInfoEntryId.value;
      const originalLabel = t("submitForReview");
      els.addInfoSubmitBtn.disabled = true;
      els.addInfoSubmitBtn.textContent = t("submittingBtn");

      try {
        const formData = new FormData(els.addInfoForm);
        await fetchJson(`/api/entries/${entryId}/additions`, {
          method: "POST",
          body: formData,
        });
        els.addInfoForm.reset();
        els.addFilePreviewList.innerHTML = "";
        closeModal("addInfoModal");
        showToast(t("toastAdditionSubmitted"));
        await loadStats();
      } catch (err) {
        els.addInfoFeedback.textContent = err.message;
        els.addInfoFeedback.className = "form-feedback error";
        els.addInfoFeedback.scrollIntoView({ behavior: "smooth", block: "nearest" });
      } finally {
        els.addInfoSubmitBtn.disabled = false;
        els.addInfoSubmitBtn.textContent = originalLabel;
      }
    });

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
    await refreshAll();
  }

  boot();
})();
