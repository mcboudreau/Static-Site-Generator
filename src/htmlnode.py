class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
         raise NotImplementedError
    
    def props_to_html(self):

        if not self.props:
            return ""
        
        return "".join(f' {k}="{v}"' for k, v in self.props.items())
    
    def __repr__(self):
        return (
            f"HTMLNode(tag={self.tag!r}, value={self.value!r}, "
            f"children={self.children!r}, props={self.props!r})"
        )
    
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        if value is None:
            raise ValueError("LeafNode must have a value")
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")
        
        if self.tag == None:
            return self.value
        
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    
class ParentNode(HTMLNode):

    def __init__(self, tag, children, props=None):
        if tag is None:
            raise ValueError("a tag is needed")
        if children is None:
            raise ValueError("There are no children for this node")
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("a tag is needed")
        if self.children is None:
            raise ValueError("There are no children for this node")
        
        child_list = [child.to_html() for child in self.children]
        children_html = "".join(child_list)

        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
            
    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"