// Background script (Firefox MV3): sidebar action, context menu, and 2-way auth session sync.

const api = globalThis.browser || globalThis.chrome;
const MENU_ID = 'check-selection';

api.runtime.onInstalled.addListener(() => {
  const title = api.i18n?.getMessage('contextMenuCheck') || 'Check with Stellar AI Detector';
  api.contextMenus.removeAll(() => {
    api.contextMenus.create({
      id: MENU_ID,
      title,
      contexts: ['selection'],
    });
  });
});

// Toggle Firefox sidebar synchronously inside user-gesture handler.
api.action?.onClicked?.addListener(() => {
  api.sidebarAction?.toggle?.();
});

api.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId !== MENU_ID || !tab) return;
  // Open sidebar synchronously while the user gesture is still active.
  api.sidebarAction?.open?.();
  api.storage.session.set({
    pending: {
      text: info.selectionText || '',
      sourceUrl: tab.url || '',
      extractionMode: 'selection',
      autoCheck: true,
      at: Date.now(),
    },
  });
});

// Notify open sidebar when a Stellar auth/verify tab completes so 2-way SSO unlocks immediately.
api.tabs.onUpdated.addListener((_tabId, changeInfo, tab) => {
  if (changeInfo.status !== 'complete' || !tab?.url) return;
  if (tab.url.startsWith('https://detector.stellar-insights.com/')) {
    Promise.resolve(api.runtime.sendMessage({ type: 'AUTH_SESSION_UPDATED' })).catch(() => {});
  }
});
