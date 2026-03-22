"""
示例：使用论文排版Agent（Word版）
"""

from paper_formatter.agent import PaperFormatterAgent


def example_text_formatting():
    """示例：格式化文本论文"""
    
    sample_paper = """
基于深度学习的图像识别技术研究
作者：张三，李四，王五
单位：某某大学计算机科学与技术学院
摘要：本文提出了一种基于深度学习的图像识别方法。通过引入注意力机制和残差连接，有效提升了模型的识别准确率。实验结果表明，该方法在多个公开数据集上均取得了优异的性能表现。
关键词：深度学习；图像识别；注意力机制；卷积神经网络

一、引言
随着人工智能技术的快速发展，图像识别技术在各个领域得到了广泛应用。传统的图像识别方法主要依赖于手工设计的特征，这些方法在复杂场景下的表现往往不尽如人意。近年来，深度学习技术的兴起为图像识别带来了新的突破。

卷积神经网络作为深度学习在计算机视觉领域的重要应用，通过多层非线性变换自动学习图像特征，大大提高了识别准确率。然而，随着网络深度的增加，梯度消失和梯度爆炸问题逐渐显现，限制了模型性能的进一步提升。

二、相关工作
在图像识别领域，研究者们提出了多种深度学习模型。LeNet-5是最早应用于手写数字识别的卷积神经网络，为后续研究奠定了基础。AlexNet通过引入ReLU激活函数和Dropout技术，在ImageNet竞赛中取得了突破性进展。

VGG网络通过使用更小的卷积核和更深的网络结构，进一步提升了模型性能。ResNet通过引入残差连接，有效解决了深度网络中的梯度消失问题，使得训练超深网络成为可能。

三、方法
本文提出的方法主要包括三个创新点：首先，引入多尺度注意力机制，使模型能够关注图像中的重要区域；其次，采用改进的残差连接结构，增强特征传递能力；最后，设计了一种新的损失函数，提高模型对难样本的学习能力。

多尺度注意力机制通过在不同尺度上计算注意力权重，使模型能够同时捕捉局部和全局特征。改进的残差连接在传统残差块的基础上增加了特征融合模块，提高了特征表达能力。

四、实验
我们在CIFAR-10、CIFAR-100和ImageNet三个公开数据集上进行了实验。实验结果表明，本文方法在CIFAR-10上达到了95.6%的准确率，在CIFAR-100上达到了78.3%的准确率，在ImageNet上达到了76.5%的Top-1准确率。

与现有方法相比，本文方法在所有数据集上都取得了更好的性能。特别是在CIFAR-100数据集上，相比ResNet-50提升了3.2个百分点。

五、结论
本文提出了一种基于深度学习的图像识别方法。通过引入多尺度注意力机制、改进的残差连接和新的损失函数，有效提升了模型的识别准确率。实验结果验证了方法的有效性。

未来工作将探索将该方法应用于其他计算机视觉任务，如目标检测和语义分割。同时，我们也将研究如何进一步降低模型的计算复杂度，使其能够在移动设备上运行。

[1] LeCun Y, Bottou L, Bengio Y, et al. Gradient-based learning applied to document recognition[J]. Proceedings of the IEEE, 1998, 86(11): 2278-2324.
[2] Krizhevsky A, Sutskever I, Hinton G E. ImageNet classification with deep convolutional neural networks[C]//Advances in neural information processing systems. 2012: 1097-1105.
[3] He K, Zhang X, Ren S, et al. Deep residual learning for image recognition[C]//Proceedings of the IEEE conference on computer vision and pattern recognition. 2016: 770-778.
"""
    
    print("示例1：格式化文本论文")
    print("=" * 50)
    
    agent = PaperFormatterAgent(journal_name="default")
    output_path = agent.format_text(sample_paper, "example_output.docx")
    
    print(f"✓ 格式化完成！")
    print(f"✓ 输出文件：{output_path}")
    print()


def example_file_formatting():
    """示例：格式化文件论文"""
    
    print("示例2：格式化文件论文")
    print("=" * 50)
    
    agent = PaperFormatterAgent(journal_name="计算机学报")
    output_path = agent.format_file("sample_paper.txt", "example_output_journal.docx")
    
    print(f"✓ 格式化完成！")
    print(f"✓ 输出文件：{output_path}")
    print(f"✓ 使用格式：计算机学报")
    print()


def example_custom_journal():
    """示例：使用自定义期刊格式"""
    
    print("示例3：使用不同期刊格式")
    print("=" * 50)
    
    sample_paper = """
机器学习在自然语言处理中的应用研究
作者：赵六
单位：某某研究院
摘要：本文综述了机器学习在自然语言处理领域的应用。
关键词：自然语言处理；机器学习；深度学习

一、引言
自然语言处理是人工智能的重要分支。

二、方法
我们使用了多种机器学习方法。
"""
    
    journals = ["default", "计算机学报", "软件学报"]
    
    for journal in journals:
        agent = PaperFormatterAgent(journal_name=journal)
        output_path = f"example_{journal}.docx"
        agent.format_text(sample_paper, output_path)
        print(f"✓ {journal} 格式：{output_path}")
    
    print()


if __name__ == '__main__':
    print("论文排版Agent - 使用示例（Word版）")
    print("=" * 50)
    print()
    
    example_text_formatting()
    
    print("提示：运行 'python cli.py --help' 查看命令行使用方法")
    print("提示：运行 'python web.py' 启动Web界面")
