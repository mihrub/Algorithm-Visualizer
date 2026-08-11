import { useState, type ReactNode } from 'react'

export interface Tab {
  id: string
  label: string
  shortcut?: string  // keyboard shortcut letter
  content: ReactNode
}

interface TabPanelProps {
  tabs: Tab[]
  activeTab?: string
  onTabChange?: (tabId: string) => void
}

export default function TabPanel({ tabs, activeTab: controlledTab, onTabChange }: TabPanelProps) {
  const [internalTab, setInternalTab] = useState(tabs[0]?.id || '')
  const activeTab = controlledTab ?? internalTab

  const handleTabClick = (tabId: string) => {
    if (onTabChange) onTabChange(tabId)
    else setInternalTab(tabId)
  }

  const currentTab = tabs.find(t => t.id === activeTab) || tabs[0]

  return (
    <div className="flex flex-col w-full h-full min-h-[200px] overflow-hidden bg-panel">
      {/* Tab bar */}
      <div className="flex items-center border-b border-token bg-graphite/40 px-2 shrink-0 select-none overflow-x-auto custom-scrollbar">
        {tabs.map(tab => {
          const isActive = tab.id === activeTab
          return (
            <button
              key={tab.id}
              onClick={() => handleTabClick(tab.id)}
              className={`px-3 py-2 text-[11.5px] font-sans font-medium transition-colors relative flex items-center gap-1 shrink-0 whitespace-nowrap
                ${isActive ? 'text-amber bg-panel font-bold' : 'text-chalk-muted hover:text-chalk'}`}
            >
              <span>{tab.label}</span>
              {tab.shortcut && (
                <span className={`text-[9.5px] font-mono ${isActive ? 'text-amber/70' : 'text-chalk-muted/50'}`}>
                  [{tab.shortcut}]
                </span>
              )}
              {/* Amber underline */}
              {isActive && (
                <div className="absolute bottom-0 left-0 right-0 h-[2px] bg-amber shadow-[0_0_8px_rgba(245,158,11,0.6)]" />
              )}
            </button>
          )
        })}
      </div>

      {/* Tab content */}
      <div className="flex-1 overflow-y-auto custom-scrollbar p-3 min-h-0">
        {currentTab?.content}
      </div>
    </div>
  )
}
