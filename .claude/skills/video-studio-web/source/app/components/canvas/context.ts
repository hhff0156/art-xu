import { createContext } from "react";

/** Actions a custom node may call back into the canvas. Provided by CanvasTab. */
export interface CanvasActions {
  runNode: (id: string) => void;
}

export const CanvasActionsContext = createContext<CanvasActions>({
  runNode: () => {},
});
