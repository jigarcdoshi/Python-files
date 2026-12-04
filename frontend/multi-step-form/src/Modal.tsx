import type { ReactNode } from "react";
import { useEffect, useRef } from "react";
type ModalProps = {
    isOpen: boolean;
    onClose: () => void;
    children: ReactNode;
}
function Modal(props: ModalProps) {
    const { isOpen, onClose, children } = props
    const overlayRef = useRef<HTMLDivElement>(null)
    const contentRef = useRef<HTMLDivElement>(null)
    const closeButtonRef = useRef<HTMLButtonElement>(null)

    useEffect(() => {

        if (!isOpen) return;

        const overlay = overlayRef.current
        const content = contentRef.current
        const closeButton = closeButtonRef.current
        if (!overlay || !content || !closeButton) return

        // const listeners: Array<{
        //     element: HTMLElement
        //     handler: EventListener
        //     capture: boolean
        // }> = [
        //     { element: overlay, handler: () => console.log("Overlay capture"), capture: true },
        //     { element: content, handler: () => console.log("Modal content capture"), capture: true },
        //     { element: closeButton, handler: () => console.log("Button capture"), capture: true },
        //     { element: closeButton, handler: () => console.log("Button bubble"), capture: false },
        //     { element: content, handler: () => console.log("Modal content bubble"), capture: false },
        //     { element: overlay, handler: () => console.log("Overlay bubble"), capture: false },
        // ]

        // listeners.forEach(({ element, handler, capture }) => {
        //     element.addEventListener("click", handler, capture)
        // })

        // overlay.addEventListener
        function handleKeyDown(event: KeyboardEvent) {
            if (event.key === "Escape") {
                onClose();
            }
        }

        window.addEventListener("keydown", handleKeyDown)

        return () => {
            window.removeEventListener("keydown", handleKeyDown)
            // listeners.forEach(({ element, handler, capture }) => {
            //     element.removeEventListener("click", handler, capture)
            // })
        }

    }, [isOpen, onClose])


    return (
        <>
            {
                isOpen &&
                <div
                    className="modal-overlay"
                    ref={overlayRef}
                    onClick={(event) => {
                        if (event.target === event.currentTarget) onClose()
                    }}
                >
                    <div
                        className="modal-content"
                        ref={contentRef}
                        role="dialog"
                        aria-modal="true"
                    >
                        {children}
                        <button ref={closeButtonRef} onClick={onClose}>Close</button>
                    </div>
                </div>
            }
        </>
  )
}

export default Modal
