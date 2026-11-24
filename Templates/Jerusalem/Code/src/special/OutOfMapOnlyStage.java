package special;

import vt.*;

public class OutOfMapOnlyStage extends Stage {
	private Node node; 
	
	public OutOfMapOnlyStage(Node node, Move[] moves) {
		super(node, "OutOfMapOnly", 1, node.getEinschaltProgramm().getUmlaufZeit(), false, moves);
		this.node = node;
	}

	protected void deactivated() {
		
	}

	public int getMaxExt() {
		return 0;
	}

	public int getMinExt() {
		return 0;
	}

	public Phase phasenFunktion() {
		if (getPhasenZeit() >= getPhLenMS()) {
			return startNextPhase(node.MainPhase);
		}
		node.setExitMapOnly();
		return KEINE_UMSCHALTUNG;
	}
}
