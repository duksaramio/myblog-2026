import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const postSchema = z.object({
	title: z.string(),
	description: z.string(),
	pubDate: z.coerce.date(),
	draft: z.boolean().optional().default(false),
	tags: z.array(z.string()).optional().default([]),
	audioUrl: z.string().optional(),
	image: z.string().optional(),
	lang: z.enum(['en', 'ko', 'zh']).optional().default('en'),
});

const postKoSchema = z.object({
	title: z.string(),
	description: z.string(),
	pubDate: z.coerce.date(),
	draft: z.boolean().optional().default(false),
	tags: z.array(z.string()).optional().default([]),
	audioUrl: z.string().optional(),
	image: z.string().optional(),
	lang: z.enum(['en', 'ko', 'zh']).optional().default('ko'),
});

const postZhSchema = z.object({
	title: z.string(),
	description: z.string(),
	pubDate: z.coerce.date(),
	draft: z.boolean().optional().default(false),
	tags: z.array(z.string()).optional().default([]),
	audioUrl: z.string().optional(),
	image: z.string().optional(),
	lang: z.enum(['en', 'ko', 'zh']).optional().default('zh'),
});

const blog = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
	schema: postSchema,
});

const nakseojang = defineCollection({
	loader: glob({ pattern: 'index.md', base: './src/content/nakseojang' }),
	schema: z.object({
		title: z.string().optional().default('Scribbles'),
		description: z.string().optional().default(''),
	}),
});

const blog_ko = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/blog_ko' }),
	schema: postKoSchema,
});

const blog_zh = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/blog_zh' }),
	schema: postZhSchema,
});

const createStudyGuideSchema = (defaultLang: 'en' | 'ko' | 'zh') =>
	z.object({
		bookId: z.string(),
		title: z.string(),
		description: z.string(),
		updatedDate: z.coerce.date(),
		lang: z.enum(['en', 'ko', 'zh']).optional().default(defaultLang),
	});

const study_guides = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/study_guides' }),
	schema: createStudyGuideSchema('en'),
});

const study_guides_ko = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/study_guides_ko' }),
	schema: createStudyGuideSchema('ko'),
});

const study_guides_zh = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/study_guides_zh' }),
	schema: createStudyGuideSchema('zh'),
});

export const collections = {
	blog,
	nakseojang,
	blog_ko,
	blog_zh,
	study_guides,
	study_guides_ko,
	study_guides_zh,
};
