import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'

export default function FullscreenMenu() {
  const [isOpen, setIsOpen] = useState(false)

  const menuItems = [
    { title: "Algorithms", subtitle: "Visualized" },
    { title: "Comparison", subtitle: "Side-by-side" },
    { title: "Theory Map", subtitle: "P vs NP" },
    { title: "About", subtitle: "The project" }
  ]

  return (
    <>
      <button 
        onClick={() => setIsOpen(true)}
        className="fixed top-8 right-8 z-50 w-12 h-12 flex flex-col items-center justify-center gap-2 group mix-blend-difference text-white hover:scale-110 transition-transform"
      >
        <span className="w-8 h-[2px] bg-white group-hover:w-6 transition-all duration-300"></span>
        <span className="w-8 h-[2px] bg-white group-hover:w-10 transition-all duration-300"></span>
      </button>

      <AnimatePresence>
        {isOpen && (
          <motion.div 
            initial={{ y: "-100%" }}
            animate={{ y: "0%" }}
            exit={{ y: "-100%" }}
            transition={{ duration: 0.8, ease: [0.76, 0, 0.24, 1] }}
            className="fixed inset-0 bg-[#0a0a0a] z-[100] flex flex-col justify-center px-12 md:px-32"
          >
            <button 
              onClick={() => setIsOpen(false)}
              className="absolute top-8 right-8 w-12 h-12 flex items-center justify-center text-white/50 hover:text-white transition-colors"
            >
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
              </svg>
            </button>

            <div className="flex flex-col gap-6 md:gap-8">
              {menuItems.map((item, i) => (
                <motion.div
                  key={item.title}
                  initial={{ opacity: 0, y: 50 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: 30 }}
                  transition={{ delay: 0.3 + (i * 0.1), duration: 0.6, ease: [0.33, 1, 0.68, 1] }}
                  className="group cursor-pointer flex flex-col"
                  onClick={() => setIsOpen(false)}
                >
                  <span className="text-sm text-gray-500 font-mono mb-2 uppercase tracking-widest">{item.subtitle}</span>
                  <div className="relative overflow-hidden inline-block w-fit">
                    <span className="text-5xl md:text-8xl font-black text-white/90 group-hover:text-white transition-colors" style={{ fontSize: 'clamp(3rem, 8vw, 8rem)' }}>
                      {item.title}
                    </span>
                    <motion.div 
                      className="absolute bottom-0 left-0 w-full h-[4px] md:h-[8px] bg-white transform origin-left"
                      initial={{ scaleX: 0 }}
                      whileHover={{ scaleX: 1 }}
                      transition={{ duration: 0.4, ease: "easeOut" }}
                    />
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  )
}
