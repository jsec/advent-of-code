export interface ITreeNode {
  children: ITreeNode[];
  parent: ITreeNode | undefined;
}

export class TreeNode implements ITreeNode {
  public children: ITreeNode[];
  public parent: ITreeNode | undefined;

  constructor(parent: ITreeNode | undefined) {
    this.parent = parent;
    this.children = [];
  }
}
